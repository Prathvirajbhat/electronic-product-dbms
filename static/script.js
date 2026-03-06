document.addEventListener("DOMContentLoaded", function () {
  fetchProducts(); // Fetch products on page load

  document.getElementById("searchInput").addEventListener("input", function () {
    filterProducts(this.value.toLowerCase()); // Enable search functionality
  });
});

function fetchProducts() {
  fetch("/products")
    .then((response) => response.json())
    .then((products) => {
      displayProducts(products); // Display fetched products
    })
    .catch((error) => console.error("Error fetching products:", error));
}

function displayProducts(products) {
  let tableBody = document.getElementById("productTable");
  tableBody.innerHTML = ""; // Clear existing table before inserting

  products.forEach((product) => {
    let row = document.createElement("tr");

    row.innerHTML = `
            <td>${product.name}</td>
            <td>${product.category}</td>
            <td class="price">₹${product.price}</td>
            <td>${product.stock}</td>
            <td>
                <form action="/place_order" method="GET">
                    <input type="hidden" name="product_name" value="${product.name}">
                    <input type="hidden" name="price" class="hidden-price" value="${product.price}">
                    
                    <label>Qty:</label>
                    <input type="number" name="quantity" class="quantity" value="1" min="1" max="${product.stock}" required>

                    <span class="total-price">₹${product.price}</span>

                    <button type="submit">Buy</button>
                </form>
            </td>
        `;

    tableBody.appendChild(row);
  });

  // Attach event listener to quantity inputs after products are displayed
  document.querySelectorAll(".quantity").forEach((input) => {
    input.addEventListener("input", function () {
      let row = this.closest("tr");
      let price = parseFloat(row.querySelector(".hidden-price").value);
      let quantity = parseInt(this.value) || 1; // Default to 1 if empty
      let totalPrice = price * quantity;

      row.querySelector(".total-price").textContent =
        "₹" + totalPrice.toFixed(2);
    });
  });
}

function filterProducts(query) {
  let rows = document.querySelectorAll("#productTable tr");
  rows.forEach((row) => {
    let productName = row.cells[0].innerText.toLowerCase();
    row.style.display = productName.includes(query) ? "" : "none";
  });
}
