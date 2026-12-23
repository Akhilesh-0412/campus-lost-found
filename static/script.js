const searchInput = document.getElementById("searchInput");

searchInput.addEventListener("input", function () {

    let searchValue = searchInput.value.toLowerCase();

    let cards = document.querySelectorAll(".item-card");

    cards.forEach(function (card) {

        let itemName = card.innerText.toLowerCase();

        if (itemName.includes(searchValue)) {
            card.style.display = "block";
        } else {
            card.style.display = "none";
        }

    });

});