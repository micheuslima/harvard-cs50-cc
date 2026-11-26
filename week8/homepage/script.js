const button = document.querySelector("#suggest");

if (button) {
    const topics = ["Ponteiros em C", "Junções em SQL", "Rotas em Flask"];
    let index = 0;
    button.addEventListener("click", () => {
        document.querySelector("#topic").textContent = topics[index];
        index = (index + 1) % topics.length;
    });
}
