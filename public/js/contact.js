(function () {
  var form = document.getElementById("contact-form");
  if (!form) return;

  var successBox = document.getElementById("form-success");

  form.addEventListener("submit", function (event) {
    event.preventDefault();
    var nameField = form.elements.name;
    var emailField = form.elements.email;
    var messageField = form.elements.message;
    var name = nameField.value.trim();
    var email = emailField.value.trim();
    var message = messageField.value.trim();
    var emailOk = new RegExp(form.dataset.emailPattern).test(email);
    var checks = [
      [nameField, "name-error", name.length < Number(form.dataset.nameMin) || name.length > Number(form.dataset.nameMax), form.dataset.errName],
      [emailField, "email-error", !emailOk || email.length > Number(form.dataset.emailMax), form.dataset.errEmail],
      [messageField, "message-error", message.length < Number(form.dataset.messageMin) || message.length > Number(form.dataset.messageMax), form.dataset.errMessage]
    ];
    var firstInvalid = null;
    checks.forEach(function (check) {
      var field = check[0];
      var box = document.getElementById(check[1]);
      var invalid = check[2];
      field.setAttribute("aria-invalid", invalid ? "true" : "false");
      box.hidden = !invalid;
      box.textContent = invalid ? check[3] : "";
      if (invalid && !firstInvalid) firstInvalid = field;
    });
    if (firstInvalid) {
      successBox.hidden = true;
      firstInvalid.focus();
      return;
    }
    successBox.hidden = false;
    var body = name + "\n" + email + "\n\n" + message;
    var href = "mailto:" + form.dataset.to
      + "?subject=" + encodeURIComponent(form.dataset.subject)
      + "&body=" + encodeURIComponent(body);
    var opener = document.createElement("a");
    opener.href = href;
    opener.hidden = true;
    document.body.appendChild(opener);
    opener.click();
    opener.remove();
  });
})();
