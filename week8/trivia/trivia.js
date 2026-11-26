function report(target, feedback, correct) {
    target.classList.toggle("correct", correct);
    target.classList.toggle("incorrect", !correct);
    feedback.textContent = correct ? "Correct!" : "Incorrect";
}

const choices = document.querySelector("#choices");
choices.addEventListener("click", (event) => {
    const selected = event.target.closest("button");
    if (!selected) {
        return;
    }
    for (const button of choices.querySelectorAll("button")) {
        button.classList.remove("correct", "incorrect");
    }
    report(selected, document.querySelector("#choice-feedback"), selected.dataset.correct === "true");
});

document.querySelector("#free-response").addEventListener("submit", (event) => {
    event.preventDefault();
    const answer = document.querySelector("#answer");
    report(answer, document.querySelector("#text-feedback"), answer.value.trim().toLowerCase() === "saturn");
});
