class CustomFooter extends HTMLElement {
  connectedCallback() {
    this.attachShadow({ mode: 'open' });
    this.shadowRoot.innerHTML = `
      <style>
        :host {
          display: block;
          width: 100%;
          background-color: #f9fafb;
          border-top: 1px solid #e5e7eb;
          padding: 2rem 0;
          margin-top: auto;
        }
        .footer-container {
          max-width: 1280px;
          margin: 0 auto;
          padding: 0 1rem;
          display: flex;
          flex-direction: column;
          gap: 2rem;
        }
        .footer-top {
          display: grid;
          grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
          gap: 2rem;
        }
        .footer-brand {
          display: flex;
          flex-direction: column;
          gap: 1rem;
        }
        .logo {
          display: flex;
          align-items: center;
          font-size: 1.25rem;
          font-weight: 600;
          color: #1f2937;
        }
        .logo-icon {
          margin-right: 0.5rem;
          color: #3b82f6;
        }
        .footer-text {
          color: #6b7280;
          line-height: 1.5;
        }
        .footer-links {
          display: flex;
          flex-direction: column;
          gap: 0.75rem;
        }
        .footer-title {
          font-weight: 600;
          color: #1f2937;
          margin-bottom: 0.5rem;
        }
        .footer-link {
          color: #6b7280;
          text-decoration: none;
          transition: color 0.2s;
        }
        .footer-link:hover {
          color: #3b82f6;
        }
        .footer-bottom {
          border-top: 1px solid #e5e7eb;
          padding-top: 2rem;
          display: flex;
          flex-direction: column;
          gap: 1rem;
          align-items: center;
          text-align: center;
        }
        .footer-copyright {
          color: #6b7280;
          font-size: 0.875rem;
        }
        .footer-social {
          display: flex;
          gap: 1rem;
        }
        .social-link {
          color: #6b7280;
          transition: color 0.2s;
        }
        .social-link:hover {
          color: #3b82f6;
        }
        @media (min-width: 768px) {
          .footer-bottom {
            flex-direction: row;
            justify-content: space-between;
            text-align: left;
          }
        }
      </style>
      <div class="footer-container">
        <div class="footer-top">
          <div class="footer-brand">
            <div class="logo">
              <i data-feather="camera" class="logo-icon"></i>
              FaceSnap
            </div>
            <p class="footer-text">
              Smart facial recognition for seamless attendance tracking in schools and workplaces.
            </p>
          </div>
          <div class="footer-links">
            <h4 class="footer-title">Product</h4>
            <a href="#" class="footer-link">Features</a>
            <a href="#" class="footer-link">Pricing</a>
            <a href="#" class="footer-link">API</a>
            <a href="#" class="footer-link">Integrations</a>
          </div>
          <div class="footer-links">
            <h4 class="footer-title">Company</h4>
            <a href="#" class="footer-link">About</a>
            <a href="#" class="footer-link">Blog</a>
            <a href="#" class="footer-link">Careers</a>
            <a href="#" class="footer-link">Contact</a>
          </div>
          <div class="footer-links">
            <h4 class="footer-title">Legal</h4>
            <a href="#" class="footer-link">Privacy</a>
            <a href="#" class="footer-link">Terms</a>
            <a href="#" class="footer-link">Security</a>
          </div>
        </div>
        <div class="footer-bottom">
          <p class="footer-copyright">© 2023 FaceSnap. All rights reserved.</p>
          <div class="footer-social">
            <a href="#" class="social-link"><i data-feather="twitter"></i></a>
            <a href="#" class="social-link"><i data-feather="facebook"></i></a>
            <a href="#" class="social-link"><i data-feather="linkedin"></i></a>
            <a href="#" class="social-link"><i data-feather="github"></i></a>
          </div>
        </div>
      </div>
    `;
  }
}
customElements.define('custom-footer', CustomFooter);
