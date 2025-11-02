// ====== Mobile Menu Toggle ======
const mobileMenuBtn = document.querySelector('.mobile-menu-btn');
const nav = document.querySelector('header nav');

if (mobileMenuBtn) {
  mobileMenuBtn.addEventListener('click', () => {
    nav.classList.toggle('active');
  });

  // Close menu when clicking on a link
  document.querySelectorAll('header nav a').forEach(link => {
    link.addEventListener('click', () => {
      nav.classList.remove('active');
    });
  });
}

// ====== Smooth Scrolling ======
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
  anchor.addEventListener('click', function (e) {
    e.preventDefault();
    const target = document.querySelector(this.getAttribute('href'));
    if (target) {
      target.scrollIntoView({
        behavior: 'smooth',
        block: 'start'
      });
    }
  });
});

// ====== Header Scroll Effect ======
const header = document.querySelector('header');
window.addEventListener('scroll', () => {
  if (window.scrollY > 50) {
    header.classList.add('scrolled');
  } else {
    header.classList.remove('scrolled');
  }
});

// ====== Countdown Timer ======
const targetDate = new Date("December 31, 2025 23:59:59").getTime();

function updateCountdown() {
  const now = new Date().getTime();
  const distance = targetDate - now;

  if (distance < 0) {
    document.querySelector(".countdown").innerHTML = "<h2 style='color: var(--primary-color);'>Event Started! 🎉</h2>";
    return;
  }

  const days = Math.floor(distance / (1000 * 60 * 60 * 24));
  const hours = Math.floor((distance % (1000 * 60 * 60 * 24)) / (1000 * 60 * 60));
  const minutes = Math.floor((distance % (1000 * 60 * 60)) / (1000 * 60));
  const seconds = Math.floor((distance % (1000 * 60)) / 1000);

  const daysEl = document.getElementById("days");
  const hoursEl = document.getElementById("hours");
  const minutesEl = document.getElementById("minutes");
  const secondsEl = document.getElementById("seconds");

  if (daysEl) daysEl.textContent = days.toString().padStart(2, "0");
  if (hoursEl) hoursEl.textContent = hours.toString().padStart(2, "0");
  if (minutesEl) minutesEl.textContent = minutes.toString().padStart(2, "0");
  if (secondsEl) secondsEl.textContent = seconds.toString().padStart(2, "0");
}

setInterval(updateCountdown, 1000);
updateCountdown();

// ====== GSAP Animations ======
window.addEventListener('load', () => {
  // Header animation
  gsap.from('header', {
    y: -100,
    opacity: 0,
    duration: 1,
    ease: 'power3.out'
  });

  // Hero content animations
  gsap.from('.hero-content h1', {
    opacity: 0,
    scale: 0.5,
    duration: 1,
    delay: 0.3,
    ease: 'back.out(1.7)'
  });

  gsap.from('.hero-content .tagline', {
    opacity: 0,
    y: 30,
    duration: 1,
    delay: 0.6,
    ease: 'power2.out'
  });

  gsap.from('.countdown', {
    opacity: 0,
    y: 50,
    duration: 1,
    delay: 0.9,
    ease: 'power2.out'
  });

  gsap.from('.hero-content .btn', {
    opacity: 0,
    scale: 0.8,
    duration: 1,
    delay: 1.2,
    stagger: 0.2,
    ease: 'elastic.out(1, 0.5)'
  });

  // Logo floating animation
  gsap.to('.logo', {
    y: 15,
    repeat: -1,
    yoyo: true,
    ease: 'sine.inOut',
    duration: 2
  });

  // Button pulse animation
  gsap.to('.btn-primary', {
    scale: 1.05,
    repeat: -1,
    yoyo: true,
    duration: 1.5,
    ease: 'sine.inOut'
  });

  // Scroll-triggered animations for sections
  gsap.utils.toArray('.content').forEach((section, i) => {
    gsap.from(section, {
      scrollTrigger: {
        trigger: section,
        start: 'top 80%',
        toggleActions: 'play none none reverse'
      },
      opacity: 0,
      y: 100,
      duration: 1,
      ease: 'power4.out'
    });
  });

  // Animate cards on scroll
  gsap.utils.toArray('.about-card, .track, .prize, .rule-card, .announcement, .contact-card').forEach((el, i) => {
    gsap.from(el, {
      scrollTrigger: {
        trigger: el,
        start: 'top 85%',
        toggleActions: 'play none none reverse'
      },
      opacity: 0,
      y: 50,
      duration: 0.8,
      delay: i * 0.1,
      ease: 'power2.out'
    });
  });

  // Parallax effect for orbs
  gsap.utils.toArray('.orb').forEach((orb, i) => {
    gsap.to(orb, {
      scrollTrigger: {
        trigger: 'body',
        start: 'top top',
        end: 'bottom bottom',
        scrub: true
      },
      y: (i + 1) * 100,
      rotation: 360,
      ease: 'none'
    });
  });
});

// ====== Form Submission ======
const registrationForm = document.getElementById('registrationForm');
const formMessage = document.getElementById('formMessage');

if (registrationForm) {
  registrationForm.addEventListener('submit', async (e) => {
    e.preventDefault();

    // Get form data
    const formData = new FormData(registrationForm);
    const data = Object.fromEntries(formData.entries());

    // Show loading state
    const submitBtn = registrationForm.querySelector('button[type="submit"]');
    const originalText = submitBtn.textContent;
    submitBtn.textContent = 'Submitting...';
    submitBtn.disabled = true;

    try {
      // Send to backend API
      const response = await fetch('http://localhost:8000/api/register', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(data)
      });

      const result = await response.json();

      if (response.ok) {
        // Success
        formMessage.textContent = 'Registration successful! Check your email for confirmation.';
        formMessage.className = 'form-message success';
        registrationForm.reset();

        // Scroll to message
        formMessage.scrollIntoView({ behavior: 'smooth', block: 'nearest' });

        // Hide message after 5 seconds
        setTimeout(() => {
          formMessage.style.display = 'none';
        }, 5000);
      } else {
        // Error
        formMessage.textContent = result.message || 'Registration failed. Please try again.';
        formMessage.className = 'form-message error';
      }
    } catch (error) {
      console.error('Error:', error);
      formMessage.textContent = 'Network error. Please check your connection and try again.';
      formMessage.className = 'form-message error';
    } finally {
      // Reset button
      submitBtn.textContent = originalText;
      submitBtn.disabled = false;
    }
  });
}

// ====== Intersection Observer for Animations ======
const observerOptions = {
  threshold: 0.1,
  rootMargin: '0px 0px -100px 0px'
};

const observer = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      entry.target.classList.add('visible');
    }
  });
}, observerOptions);

// Observe all animated elements
document.querySelectorAll('.content, .track, .prize, .about-card').forEach(el => {
  observer.observe(el);
});

// ====== Dynamic Year Update ======
const currentYear = new Date().getFullYear();
document.querySelectorAll('footer p').forEach(p => {
  if (p.textContent.includes('©')) {
    p.textContent = p.textContent.replace(/© \d{4}/, `© ${currentYear}`);
  }
});

console.log('Innavathon 2025 - Initialized 🚀');