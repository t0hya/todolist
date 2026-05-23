(function ($) {
  function getCookie(name) {
    if (!document.cookie) {
      return null;
    }
    const cookies = document.cookie.split(';');
    for (let i = 0; i < cookies.length; i++) {
      const cookie = cookies[i].trim();
      if (cookie.substring(0, name.length + 1) === name + '=') {
        return decodeURIComponent(cookie.substring(name.length + 1));
      }
    }
    return null;
  }

  function csrfSafeMethod(method) {
    return /^(GET|HEAD|OPTIONS|TRACE)$/i.test(method);
  }

  $.ajaxSetup({
    beforeSend: function (xhr, settings) {
      if (csrfSafeMethod(settings.type) || this.crossDomain) {
        return;
      }
      const token =
        getCookie('csrftoken') ||
        $('input[name=csrfmiddlewaretoken]').first().val();
      if (token) {
        xhr.setRequestHeader('X-CSRFToken', token);
      }
    },
  });
})(jQuery);
