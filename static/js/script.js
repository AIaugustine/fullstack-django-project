document.addEventListener("DOMContentLoaded", () => {
  const revealItems = document.querySelectorAll(".reveal");

  const revealObserver = new IntersectionObserver(
    (entries, observer) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("visible");
          observer.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.15, rootMargin: "0px 0px -40px 0px" },
  );

  revealItems.forEach((item) => revealObserver.observe(item));

  const testimonials = [
    {
      quote:
        "The team made our first home purchase feel simple, safe, and stress-free. Their communication was excellent from start to finish.",
      name: "Emilia Udok",
      role: "Home Buyer",
      image:
        "/static/Images/mama.png",
    },
    {
      quote:
        "From property viewings to negotiation, everything was handled with care. The experience felt polished and very professional.",
      name: "Amina Yusuf",
      role: "Investor",
      image:
        "/static/Images/jemi.png",
    },
    {
      quote:
        "They understood exactly what I needed and found a location that matched my budget, lifestyle, and long-term goals.",
      name: "Tunde Okoye",
      role: "Tenant",
      image:
        "/static/Images/miracle.png",
    },
    {
      quote:
        "Excellent attention to detail and very responsive throughout the process. I would happily recommend them to anyone.",
      name: "Bola Adeyemi",
      role: "Seller",
      image:
        "/static/Images/mama.png",
    },
    {
      quote:
        "Their advice on value and timing helped me make a much smarter decision. The whole journey felt guided and reassuring.",
      name: "Emeka Nwosu",
      role: "Buyer",
      image:
        "/static/Images/jemi.png",
    },
  ];

  const track = document.getElementById("testimonialTrack");
  const visibleCount = () => (window.innerWidth < 768 ? 1 : 3);
  let activeIndex = 0;
  let autoplayTimer = null;

  function buildStars() {
    return (
      '<div class="testimonial-stars" aria-label="5 star rating">' +
      '<i class="bi bi-star-fill"></i>'.repeat(5) +
      "</div>"
    );
  }

  function renderTestimonials() {
    if (!track) return;

    const count = visibleCount();
    track.innerHTML = "";

    const indices = [];
    for (let i = 0; i < count; i++) {
      indices.push((activeIndex + i) % testimonials.length);
    }

    indices.forEach((index, displayIndex) => {
      const item = testimonials[index];
      const isActive =
        count === 1 ? true : displayIndex === Math.floor(count / 2);

      const card = document.createElement("article");
      card.className = `testimonial-card ${isActive ? "active" : ""}`;

      card.innerHTML = `
        ${buildStars()}
        <p class="testimonial-quote">"${item.quote}"</p>
        <div class="testimonial-user">
          <img src="${item.image}" alt="${item.name}">
          <div>
            <strong>${item.name}</strong>
            <small class="text-muted">${item.role}</small>
          </div>
        </div>
      `;

      track.appendChild(card);
    });
  }

  function stopAutoplay() {
    if (autoplayTimer) {
      clearInterval(autoplayTimer);
      autoplayTimer = null;
    }
  }

  function startAutoplay() {
    stopAutoplay();
    autoplayTimer = setInterval(() => {
      activeIndex = (activeIndex + 1) % testimonials.length;
      renderTestimonials();
    }, 3200);
  }

  renderTestimonials();
  startAutoplay();

  window.addEventListener("resize", renderTestimonials);

  const testimonialShell = document.querySelector(".testimonial-shell");
  if (testimonialShell) {
    testimonialShell.addEventListener("mouseenter", stopAutoplay);
    testimonialShell.addEventListener("mouseleave", startAutoplay);
  }
});
