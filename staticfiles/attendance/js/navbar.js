class CustomNavbar extends HTMLElement {
  connectedCallback() {
    this.attachShadow({ mode: 'open' });
    this.shadowRoot.innerHTML = `
      <style>
        :host {
          display: block;
          width: 100%;
          background-color: white;
          box-shadow: 0 1px 3px rgba(0,0,0,0.1);
          position: sticky;
          top: 0;
          z-index: 50;
        }
        .navbar-container {
          max-width: 1280px;
          margin: 0 auto;
          padding: 0 1rem;
          height: 4rem;
          display: flex;
          align-items: center;
          justify-content: space-between;
        }
        .logo {
          font-size: 1.25rem;
          font-weight: 600;
          color: #1f2937;
          display: flex;
          align-items: center;
        }
        .logo-icon {
          margin-right: 0.5rem;
          color: #3b82f6;
        }
        .nav-links {
          display: flex;
          gap: 1.5rem;
        }
        .nav-link {
          color: #4b5563;
          font-weight: 500;
          transition: color 0.2s;
          text-decoration: none;
        }
        .nav-link:hover {
          color: #3b82f6;
        }
        .active {
          color: #3b82f6;
        }
        .user-profile {
          display: flex;
          align-items: center;
          gap: 0.5rem;
        }
        .profile-img {
          width: 2rem;
          height: 2rem;
          border-radius: 9999px;
          object-fit: cover;
        }
        @media (max-width: 768px) {
          .nav-links {
            display: none;
          }
        }
      </style>
      <div class="navbar-container">
        <a href="/" class="logo">
          <i data-feather="camera" class="logo-icon"></i>
          FaceSnap
        </a>
        <div class="nav-links">
          <a href="#" class="nav-link active">Dashboard</a>
          <a href="#" class="nav-link">Attendance</a>
          <a href="#" class="nav-link">Reports</a>
          <a href="#" class="nav-link">Settings</a>
        </div>
        <div class="user-profile">
          <img src="http://static.photos/people/200x200/5" alt="Profile" class="profile-img">
          <span class="text-sm font-medium hidden md:inline">Admin</span>
        </div>
      </div>
    `;
  }
}
customElements.define('custom-navbar', CustomNavbar);