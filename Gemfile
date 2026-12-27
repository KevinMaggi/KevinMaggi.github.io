source "https://rubygems.org"

# Hello! This is where you manage which Jekyll version is used to run.
# When you want to use a different version, change it below, save the
# file and run `bundle install`. Run Jekyll with `bundle exec`, like so:
#
#     bundle exec jekyll serve
#
# This will help ensure the proper Jekyll version is running.
# Happy Jekylling!

gem "jekyll", "~> 4.4.1"

# Minimal Mistakes theme
gem "minimal-mistakes-jekyll", "~> 4.28.1"

# To fix the bunch of warnings during the Jekyll serving, due to incompatible syntax of Minimal Mistakes' SASS files with Dart SASS (warning until Dart SASS 2.0 release, then error), block the version of jekyll-sass-converter plugin to 2.2.0, which uses deprecated SASSC instead of Dart SASS
# gem 'jekyll-sass-converter', '~> 2.2'

# Liquid 4 (the version Jekyll 4 uses) needs bigdecimal, which Ruby 3.4 and later no longer load by default
gem "bigdecimal", "~> 4.1"

# The theme's jekyll-gist plugin warns at every build unless this is installed
gem "faraday-retry", "~> 2.4"

# Windows and JRuby does not include zoneinfo files, so bundle the tzinfo-data gem and associated library.
platforms :windows, :jruby do
  gem "tzinfo", "~> 2.0"
  gem "tzinfo-data", "~> 1.2026"
end

# Performance-booster for watching directories on Windows
gem "wdm", "~> 0.2.0", :platforms => [:windows]

# Lock `http_parser.rb` gem to `v0.6.x` on JRuby builds since newer versions of the gem do not have a Java counterpart.
gem "http_parser.rb", "~> 0.6.0", :platforms => [:jruby]
