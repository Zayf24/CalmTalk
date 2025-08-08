document.addEventListener("DOMContentLoaded", function () {
    // Initialize Swiper for the Yoga section
    var yogaSwiper = new Swiper("#explore .mySwiper", {
      loop: true,
      slidesPerView: 1,
      spaceBetween: 0,
      centeredSlides: true,
      pagination: {
        el: "#explore .swiper-pagination",
        clickable: true
      },
      navigation: {
        nextEl: "#explore .swiper-button-next",
        prevEl: "#explore .swiper-button-prev"
      }
    });
  
    // Initialize MixItUp for filtering sections
    let mixer = mixitup('.mixitup-content', {
      load: { filter: '.yoga' },
      animation: {
        effects: 'fade translateY(20px)',
        duration: 300,
        easing: 'ease-out'
      }
    });
  });
  

  // ==================================================================
//   const sr=ScrollReveal({
//     origin:'top',
//     distance:'60px',
//     duration:2000,
//     delay:400,
//     // reset:true
//   })

//   sr.reveal('.wel')
  // ================================================
  document.addEventListener("DOMContentLoaded", function () {
    const navbar = document.getElementById("navbar");

    window.addEventListener("scroll", function () {
        if (window.scrollY > 50) {
            navbar.classList.add("scrolled");
        } else {
            navbar.classList.remove("scrolled");
        }
    });
});
