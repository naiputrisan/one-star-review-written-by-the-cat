// One-Star Review, Written by the Cat — tiny interactions for the page.
// The cat only ever gives one star; clicking a star says so.

(function () {
  var stars = document.querySelectorAll(".star");
  var card = document.getElementById("review-card");

  stars.forEach(function (star, index) {
    star.addEventListener("click", function () {
      var note = document.createElement("p");
      note.className = "copied star-note";
      if (index === 0) {
        note.textContent = "Purr. The review stands at one star.";
      } else {
        note.textContent = "The cat declines. One star is the review. One star is final.";
      }
      var old = card.querySelector(".star-note");
      if (old) old.remove();
      card.appendChild(note);
      if (index === 0) card.classList.add("purred");
      setTimeout(function () { note.remove(); }, 4000);
    });
  });

  var helpfulBtn = document.getElementById("helpful-btn");
  var helpfulCount = document.getElementById("helpful-count");
  helpfulBtn.addEventListener("click", function () {
    helpfulCount.textContent = String(Number(helpfulCount.textContent) + 1);
    helpfulBtn.disabled = true;
    helpfulBtn.textContent = "You found this helpful. The cat knew you would.";
  });

  var copyBtn = document.getElementById("copy-btn");
  var copiedNote = document.getElementById("copied-note");
  var reviewText = document.getElementById("review-text").textContent;
  copyBtn.addEventListener("click", function () {
    var done = function () {
      copiedNote.hidden = false;
      setTimeout(function () { copiedNote.hidden = true; }, 3000);
    };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(reviewText).then(done, done);
    } else {
      done();
    }
  });
})();
