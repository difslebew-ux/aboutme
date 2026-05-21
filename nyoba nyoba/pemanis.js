const pages = document.querySelectorAll("[data-page]");
const pageLinks = document.querySelectorAll("[data-page-link]");

const showPage = (pageName) => {
    const targetPage = document.querySelector(`[data-page="${pageName}"]`);

    if (!targetPage) {
        return;
    }

    pages.forEach((page) => {
        page.classList.toggle("is-active", page === targetPage);
    });

    pageLinks.forEach((link) => {
        link.classList.toggle("is-active", link.dataset.pageLink === pageName);
    });

    window.scrollTo({
        top: 0,
        behavior: "smooth",
    });
};

pageLinks.forEach((link) => {
    link.addEventListener("click", (event) => {
        const pageName = link.dataset.pageLink;

        if (!pageName) {
            return;
        }

        event.preventDefault();
        showPage(pageName);
        history.replaceState(null, "", `#${pageName}`);
    });
});

const initialPage = window.location.hash.replace("#", "") || "profil";
showPage(initialPage);
