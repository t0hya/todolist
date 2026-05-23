(function ($) {
  $(function () {
    const $list = $('#todo-list');
    if ($list.length === 0) {
      return;
    }

    $list.on('change', '.js-toggle-done', function () {
      const $checkbox = $(this);
      const $item = $checkbox.closest('.todo-item');
      const url = $checkbox.data('url');
      const previous = !$checkbox.prop('checked');

      $checkbox.prop('disabled', true);

      $.ajax({
        url: url,
        method: 'POST',
        dataType: 'json',
      })
        .done(function (data) {
          $item.toggleClass('todo-item--done', data.is_done);
        })
        .fail(function () {
          $checkbox.prop('checked', previous);
          window.alert('完了状態の更新に失敗しました。');
        })
        .always(function () {
          $checkbox.prop('disabled', false);
        });
    });
  });
})(jQuery);
