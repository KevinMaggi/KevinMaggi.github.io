# Encrypts the contacts of the visit cards into _data/cards.json, read by _includes/card.html and _pages/private.html.
# The values come from the environment (GitHub Actions secrets): none of them may ever be committed or printed.
# For development, "ruby tools/cards/encrypt.rb --sample" uses made-up values, which /private/ opens on localhost:4000.
require 'json'
require 'openssl'

OUTPUT = File.expand_path('../../_data/cards.json', __dir__)
ITERATIONS = 600_000 # the same as in _pages/private.html
REQUIRED = %w[CARD_KEY CARD_DETAILED_KEY CARD_SOCIAL_KEY CARD_FULL_KEY CARD_PASSPHRASE].freeze
NETWORKS = %w[facebook twitter instagram].freeze

SAMPLE = {
  'CARD_EMAIL' => 'sample@example.com', 'CARD_PHONE' => '+39 000 0000000', 'CARD_TELEGRAM' => 'sample',
  'CARD_FACEBOOK' => 'sample', 'CARD_TWITTER' => 'sample', 'CARD_INSTAGRAM' => 'sample',
  'CARD_SOCIAL_KEY' => 'CCCCCCCCCCCCCCCCCCCCCA',
  'CARD_KEY' => 'AAAAAAAAAAAAAAAAAAAAAA', 'CARD_DETAILED_KEY' => 'BBBBBBBBBBBBBBBBBBBBBA',
  'CARD_FULL_KEY' => 'DDDDDDDDDDDDDDDDDDDDDA',
  'CARD_PASSPHRASE' => 'sample passphrase for development'
}.freeze

sample = ARGV.include?('--sample')
env = sample ? SAMPLE : ENV

values = REQUIRED.to_h { |name| [name, env[name].to_s.strip] }
email = env['CARD_EMAIL'].to_s.strip
phone = env['CARD_PHONE'].to_s.strip
if [email, phone, *values.values].all?(&:empty?)
  File.delete(OUTPUT) if File.exist?(OUTPUT)
  puts 'Visit cards: no secrets set, the pages are published empty.'
  exit
end

missing = values.select { |_, value| value.empty? }.keys
abort "Visit cards: missing #{missing.join(', ')}" unless missing.empty?

# 16 bytes in base64url: 22 characters, the last of which holds only 2 bits
key_names = %w[CARD_KEY CARD_DETAILED_KEY CARD_SOCIAL_KEY CARD_FULL_KEY]
invalid = key_names.reject { |name| values[name].match?(/\A[A-Za-z0-9_-]{21}[AQgw]\z/) }
unless invalid.empty?
  abort "Visit cards: not a key: #{invalid.join(', ')}. Generate each with: ruby -rsecurerandom -e 'puts SecureRandom.urlsafe_base64(16)'"
end
keys = values.values_at(*key_names)
abort 'Visit cards: the keys must be different' if keys.uniq.size < keys.size
abort 'Visit cards: the passphrase must be at least 20 characters' if values['CARD_PASSPHRASE'].length < 20
abort 'Visit cards: the phone must be in international format (+39 ...)' unless phone.empty? || phone.match?(/\A\+[\d ]+\z/)

# AES-GCM: initialisation vector, ciphertext and tag, as Web Crypto expects them
def encrypt(data, key)
  cipher = OpenSSL::Cipher.new("aes-#{key.bytesize * 8}-gcm").encrypt
  cipher.key = key
  iv = cipher.random_iv
  iv + cipher.update(JSON.generate(data)) + cipher.final + cipher.auth_tag
end

def base64(bytes)
  [bytes].pack('m0')
end

general_key, detailed_key, social_key, full_key = keys.map { |key| "#{key.tr('-_', '+/')}==".unpack1('m0') }
general = email.empty? ? {} : { email: email }
telegram = env['CARD_TELEGRAM'].to_s.strip.delete_prefix('@')
detailed = phone.empty? ? general : general.merge(phone: phone)
social = general.dup
NETWORKS.each do |network|
  user = env["CARD_#{network.upcase}"].to_s.strip.delete_prefix('@')
  social[network] = user unless user.empty?
end
full = detailed.merge(social)
full[:telegram] = telegram unless telegram.empty?

salt = OpenSSL::Random.random_bytes(16)
hub_key = OpenSSL::KDF.pbkdf2_hmac(values['CARD_PASSPHRASE'].unicode_normalize(:nfc), salt: salt, iterations: ITERATIONS, length: 32, hash: 'SHA256')

links = { general: keys[0], detailed: keys[1], social: keys[2], full: keys[3] }
# the names of the contacts not set, so that /private/ shows no icon for them
links[:unset] = %w[email phone telegram] + NETWORKS - full.keys.map(&:to_s)
links[:unset] << 'whatsapp' if phone.empty?
output = {
  general: base64(encrypt(general, general_key)),
  detailed: base64(encrypt(detailed, detailed_key)),
  social: base64(encrypt(social, social_key)),
  full: base64(encrypt(full, full_key)),
  hub: base64(salt + encrypt(links, hub_key))
}
output[:sample] = links if sample # made-up keys only: the real ones are never written in clear
File.write(OUTPUT, JSON.generate(output))
puts 'Visit cards: encrypted.'
