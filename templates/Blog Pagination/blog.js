const itemsPerPage = 4;
let currentPage = 1;
let filteredItems = Array.from(document.querySelectorAll(".blog-item")); 

function displayBlogs() {
    const startIndex = (currentPage - 1) * itemsPerPage;
    const endIndex = startIndex + itemsPerPage;

    filteredItems.forEach((item, index) => {
        if (index >= startIndex && index < endIndex) {
            item.style.display = ""; 
        } else {
            item.style.display = "none"; 
        }
    });

    updatePagination();
}

function updatePagination() {
    const totalPages = Math.ceil(filteredItems.length / itemsPerPage);
    document.getElementById("page-number").textContent = `Page ${currentPage}`;
    document.getElementById("prevBtn").disabled = currentPage === 1;
    document.getElementById("nextBtn").disabled = currentPage === totalPages;
}

function changePage(direction) {
    currentPage += direction;

    if (currentPage < 1) currentPage = 1;
    const totalPages = Math.ceil(filteredItems.length / itemsPerPage);
    if (currentPage > totalPages) currentPage = totalPages;

    displayBlogs();
}

function myFunction() {
    const input = document.getElementById("myInput").value.toUpperCase();
    const allItems = Array.from(document.querySelectorAll(".blog-item"));

    filteredItems = allItems.filter(item => {
        const title = item.querySelector("h3").textContent.toUpperCase();
        return title.includes(input);
    });

    currentPage = 1; 
    displayBlogs();
}

displayBlogs();
