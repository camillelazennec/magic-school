function updateActiveLink() {
    const currentPage = window.location.pathname.split("/").pop();
    const navLinks = document.querySelectorAll("nav li a");

    navLinks.forEach(link => {
        link.parentElement.classList.remove("active");
        if(link.getAttribute("href") === currentPage || 
           (currentPage === "" && link.getAttribute("href") === "index.html")) {
            link.parentElement.classList.add("active");
        }
    });
}

document.addEventListener("DOMContentLoaded", updateActiveLink);

// --- Navbar active link ---
function updateActiveLink() {
    const currentPage = window.location.pathname.split("/").pop() || "personnages.html";
    const navLinks = document.querySelectorAll("nav li a");
    navLinks.forEach(link => {
        link.parentElement.classList.remove("active");
        if (link.getAttribute("href") === currentPage) {
            link.parentElement.classList.add("active");
        }
    });
}
