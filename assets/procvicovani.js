// Closed questions of chapter 12 (R94): options A–E become buttons with immediate feedback.
// The page source holds everything: the options are the lettered list in .uzavrena-otazka,
// the explanations are the lettered list in the "Ukázat řešení" callout below it, and
// data-spravne names the correct letter. Without this script both lists stay readable.
// Answers are neither stored nor sent anywhere.
(function () {
  'use strict';
  var LETTERS = ['A', 'B', 'C', 'D', 'E'];

  function solutionOf(question) {
    var el = question.nextElementSibling;
    while (el && !/^H[1-6]$/.test(el.tagName)) {
      if (el.matches('.callout[title="Ukázat řešení"]')) return el;
      el = el.nextElementSibling;
    }
    return null;
  }

  function setUp(question) {
    var list = question.querySelector('ol');
    var solution = solutionOf(question);
    var explanations = solution ? solution.querySelectorAll('.callout-body ol[type="A"] > li') : [];
    var items = list ? Array.prototype.slice.call(list.children) : [];
    var correct = LETTERS.indexOf(question.dataset.spravne);
    if (items.length !== 5 || explanations.length !== 5 || correct < 0) return;

    var options = items.map(function (item, i) {
      var button = document.createElement('button');
      button.type = 'button';
      button.className = 'moznost';
      var letter = document.createElement('span');
      letter.className = 'moznost-pismeno';
      letter.textContent = LETTERS[i] + '.';
      var text = document.createElement('span');
      text.className = 'moznost-text';
      while (item.firstChild) text.appendChild(item.firstChild);
      button.append(letter, text);
      // The live region exists before its text changes, so screen readers announce it.
      var feedback = document.createElement('div');
      feedback.className = 'zpetna-vazba';
      feedback.setAttribute('aria-live', 'polite');
      item.append(button, feedback);
      return {button: button, feedback: feedback};
    });

    var reset = document.createElement('button');
    reset.type = 'button';
    reset.className = 'vymazat-odpoved';
    reset.textContent = 'Vymazat odpověď';
    reset.hidden = true;

    function clearFeedback() {
      options.forEach(function (o) { o.feedback.replaceChildren(); o.button.removeAttribute('aria-pressed'); });
    }

    options.forEach(function (option, i) {
      option.button.addEventListener('click', function () {
        var right = i === correct;
        clearFeedback();
        option.button.setAttribute('aria-pressed', 'true');
        option.button.classList.add(right ? 'spravne' : 'nespravne');
        var verdict = document.createElement('strong');
        verdict.textContent = right ? '✓ Správně. ' : '✗ Nesprávně. ';
        var body = document.createElement('div');
        body.className = right ? 'spravne' : 'nespravne';
        body.append(verdict);
        explanations[i].childNodes.forEach(function (node) { body.append(node.cloneNode(true)); });
        body.querySelectorAll('[id]').forEach(function (el) { el.removeAttribute('id'); });
        option.feedback.append(body);
        reset.hidden = false;
      });
    });

    reset.addEventListener('click', function () {
      clearFeedback();
      options.forEach(function (o) { o.button.classList.remove('spravne', 'nespravne'); });
      reset.hidden = true;
      options[0].button.focus();
    });

    list.setAttribute('role', 'list');
    question.append(reset);
    question.classList.add('interaktivni');
  }

  document.querySelectorAll('.uzavrena-otazka').forEach(setUp);
})();
