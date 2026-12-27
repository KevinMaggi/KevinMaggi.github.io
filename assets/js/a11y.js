/* Accessibility fixes for the theme's components, applied from outside so that none is overridden. Run after main.min.js */
$(function () {
  // Search: the input is reachable with the keyboard, the results are announced
  $('input#search').removeAttr('tabindex');
  $('#results').attr('aria-live', 'polite');

  // Decorative icons are hidden from screen readers
  $('i[class*="fa-"], i.ai').attr('aria-hidden', 'true');

  // The logo repeats the site title next to it
  $('#site-brand .site-logo').attr('alt', '');

  // Buttons that open something tell whether it is open
  function reflect(selector, isOpen) {
    var button = document.querySelector(selector);
    if (!button) return;
    var update = function () { button.setAttribute('aria-expanded', isOpen(button)); };
    update();
    document.addEventListener('click', function () { setTimeout(update); });
    document.addEventListener('keyup', function () { setTimeout(update); });
  }

  reflect('.search__toggle', function () {
    return $('.search-content').hasClass('is--visible');
  });
  reflect('.greedy-nav__toggle', function () {
    return !$('.greedy-nav .hidden-links').hasClass('hidden');
  });
  reflect('.author__urls-wrapper button', function (button) {
    return button.classList.contains('open');
  });

  // Closing the search with Escape gives the focus back to its button
  $('.search-content').on('keyup', function (event) {
    if (event.key === 'Escape') $('.search__toggle').trigger('focus');
  });

  // Heading anchors added by the theme: name them outside the heading text
  $('.header-link').each(function () {
    var heading = this.parentElement.textContent.replace(/Permalink/g, '').trim();
    this.setAttribute('aria-label', 'Permalink to ' + heading);
    $(this).children().attr('aria-hidden', 'true');
  });

  // Code blocks that scroll can be scrolled with the keyboard
  $('.page__content pre').attr('tabindex', '0');
});
