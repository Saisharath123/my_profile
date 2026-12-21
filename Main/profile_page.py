# profile_page.py
from flask import url_for

def register_routes(app, render_page_func):
    @app.route("/")
    @app.route("/profile")
    def profile():
        # Note: me_image_url is injected by render_page_func in app.py when rendering this string
        profile_html = """
          <style>
            @keyframes fadeUp { from { opacity:0; transform:translateY(15px); } to { opacity:1; transform:translateY(0); } }
            
            .profile-container {
              display: grid;
              grid-template-columns: 280px 1fr;
              gap: 32px;
              animation: fadeUp 0.6s ease-out;
            }

            /* Left Sidebar: Photo + Contact */
            .profile-sidebar {
              display: flex;
              flex-direction: column;
              align-items: center;
              gap: 20px;
            }

            .avatar-frame {
              width: 240px;
              height: 240px;
              border-radius: 50%;
              padding: 6px;
              background: linear-gradient(135deg, #60A5FA, #34D399);
              box-shadow: 0 10px 25px rgba(0,0,0,0.08);
            }
            .avatar-content {
              width: 100%;
              height: 100%;
              border-radius: 50%;
              overflow: hidden;
              background: #fff;
              display: flex;
              align-items: center;
              justify-content: center;
              border: 4px solid #fff;
              position: relative;
            }
            .avatar-content img {
              width: 100%;
              height: 100%;
              object-fit: cover;
              object-position: top center;
            }
            
            .contact-box {
              width: 100%;
              background: #F8FAFC;
              border-radius: 16px;
              padding: 20px;
              border: 1px solid #E2E8F0;
            }
            .contact-link {
              display: flex;
              align-items: center;
              gap: 12px;
              color: #475569;
              text-decoration: none;
              font-size: 14px;
              font-weight: 600;
              margin-bottom: 12px;
              transition: transform 0.2s, color 0.2s;
            }
            .contact-link:last-child { margin-bottom: 0; }
            .contact-link:hover { transform: translateX(4px); color: #0EA5E9; }
            .contact-link svg { width: 18px; height: 18px; fill: currentColor; }

            /* Right Content: Bio, Stats, Certs */
            .profile-main {
              display: flex;
              flex-direction: column;
              gap: 24px;
            }

            .bio-card {
              background: #fff;
              border-radius: 20px;
              padding: 28px;
              box-shadow: 0 4px 6px -1px rgba(0,0,0,0.05);
              border: 1px solid #F1F5F9;
            }
            .bio-header {
              font-size: 24px;
              font-weight: 800;
              color: #0F172A;
              margin-bottom: 12px;
              background: linear-gradient(90deg, #0F172A, #334155);
              -webkit-background-clip: text;
              -webkit-text-fill-color: transparent;
            }
            .bio-text {
              font-size: 16px;
              line-height: 1.7;
              color: #475569;
            }

            /* Certifications */
            .section-title {
              font-size: 18px;
              font-weight: 700;
              color: #1E293B;
              margin-bottom: 12px;
              display: flex;
              align-items: center;
              gap: 8px;
            }
            .cert-grid {
              display: grid;
              grid-template-columns: repeat(auto-fit, minmax(130px, 1fr));
              gap: 12px;
            }
            .cert-card {
              background: #fff;
              border: 1px solid #E2E8F0;
              border-radius: 12px;
              padding: 12px;
              display: flex;
              flex-direction: column;
              align-items: center;
              text-align: center;
              gap: 8px;
              transition: transform 0.2s, box-shadow 0.2s;
            }
            .cert-card:hover {
              transform: translateY(-4px);
              box-shadow: 0 8px 20px -6px rgba(0,0,0,0.1);
              border-color: #CBD5E1;
            }
            .cert-img {
              width: 50px;
              height: 50px;
              object-fit: contain;
            }
            .cert-name {
              font-size: 11px;
              font-weight: 700;
              color: #334155;
              line-height: 1.3;
            }

            /* Info Grid for Teaching/Academic */

            .info-grid {
              display: grid;
              grid-template-columns: 1fr 1fr;
              gap: 20px;
            }
            .info-card {
              background: #F8FAFC;
              border-radius: 16px;
              padding: 24px;
              border: 1px solid #E2E8F0;
            }
            .info-label {
              text-transform: uppercase;
              font-size: 11px;
              font-weight: 800;
              letter-spacing: 0.05em;
              color: #94A3B8;
              margin-bottom: 8px;
            }
            
            .graphical-label {
              font-size: 22px; 
              font-weight: 900;
              text-transform: uppercase;
              letter-spacing: -0.5px;
              margin-bottom: 16px;
              background: linear-gradient(135deg, #0F172A 0%, #3b82f6 100%);
              -webkit-background-clip: text;
              -webkit-text-fill-color: transparent;
              position: relative;
              display: inline-block;
              padding-bottom: 6px;
            }
            .graphical-label::after {
              content: '';
              position: absolute;
              bottom: 0;
              left: 0;
              width: 40px;
              height: 4px;
              background: linear-gradient(90deg, #3b82f6, #06b6d4);
              border-radius: 4px;
            }
            .info-content {
              font-size: 15px;
              font-weight: 600;
              color: #334155;
              line-height: 1.6;
            }
            

            .tech-grid {
              display: grid;
              grid-template-columns: repeat(3, 1fr);
              gap: 12px;
              margin-top: 10px;
            }
            .tech-item {
              display: flex;
              flex-direction: column;
              align-items: center;
              justify-content: flex-start;
              padding: 0;
              background: #f1f5f9;
              border-radius: 12px;
              overflow: hidden;
              font-size: 11px;
              font-weight: 700;
              color: #334155;
              transition: transform 0.2s, background 0.2s;
              text-align: center;
              height: 100%;
            }
            .tech-item:hover { transform: translateY(-3px); box-shadow: 0 4px 12px rgba(0,0,0,0.1); }
            .tech-item img { 
              width: 100%; 
              height: 85px; 
              object-fit: cover; 
              display: block;
            }
            .tech-item span {
              width: 100%;
              padding: 8px 4px;
              background: #f1f5f9;
              display: flex;
              align-items: center;
              justify-content: center;
              flex-grow: 1;
            }
            .tech-item:hover span { background: #e2e8f0; }

            .lang-row {
              display: flex;
              gap: 16px;
              margin-top: 12px;
              align-items: center;
              flex-wrap: wrap;
            }
            .lang-item {
              display: flex;
              align-items: center;
              gap: 8px;
              font-size: 13px;
              font-weight: 600;
              color: #475569;
              background: #fff;
              padding: 6px 10px;
              border-radius: 20px;
              border: 1px solid #e2e8f0;
            }
            .flag-icon { 
              width: 20px; 
              height: 15px; 
              border-radius: 2px; 
              object-fit: cover; 
              box-shadow: 0 1px 2px rgba(0,0,0,0.1); 
              display: block;
            }
            
            .academic-row {
              display: flex;
              align-items: flex-start;
              gap: 16px;
              margin-bottom: 20px;
              padding: 12px;
              border-radius: 12px;
              background: #fff;
              border: 1px solid #f1f5f9;
              transition: transform 0.2s, box-shadow 0.2s;
            }
            .academic-row:last-child { margin-bottom: 0; }
            .academic-row:hover {
              transform: translateX(6px);
              box-shadow: 0 4px 12px rgba(0,0,0,0.05);
              border-color: #e2e8f0;
            }
            .academic-icon {
              width: 48px;
              height: 48px;
              object-fit: contain;
              flex-shrink: 0;
            }
            .academic-text {
              font-size: 14px;
              color: #475569;
              line-height: 1.5;
            }
            .academic-text strong { color: #0f172a; font-weight: 700; }
            
            @media (max-width: 800px) {
              .profile-container { grid-template-columns: 1fr; }
              .profile-sidebar { flex-direction: row; flex-wrap: wrap; justify-content: center; }
              .contact-box { width: auto; flex: 1; min-width: 260px; }
              .info-grid { grid-template-columns: 1fr; }
            }
          </style>

          <div class="profile-container">
            
            <!-- Sidebar -->
            <div class="profile-sidebar">
              <div class="avatar-frame">
                <div class="avatar-content">
                  {% if me_image_url %}
                    <img src="{{ me_image_url }}" alt="Sai Profile Photo">
                  {% else %}
                    <div style="width:100%;height:100%;display:flex;align-items:center;justify-content:center;background:#f1f5f9;color:#cbd5e1;font-weight:800;font-size:48px;">SAI</div>
                  {% endif %}
                </div>
              </div>

              <div class="contact-box">
                <a href="{{ url_for('contact') }}" class="contact-link">
                  <img src="{{ url_for('image_file', filename='gmail.png') }}" alt="Gmail" style="width:20px;height:20px;object-fit:contain;">
                  <span>multiclouddevops4u@gmail.com</span>
                </a>
                <a href="{{ url_for('contact') }}" class="contact-link">
                  <svg viewBox="0 0 24 24"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"></path></svg>
                  <span>+91 96665 62012</span>
                </a>
                <a href="https://www.linkedin.com/in/sai-s-n" target="_blank" class="contact-link">
                  <img src="{{ url_for('image_file', filename='linkedin.png') }}" alt="LinkedIn" style="width:20px;height:20px;object-fit:contain;">
                  <span>www.linkedin.com/in/sai-s-n</span>
                </a>
                <a href="https://github.com/Saisharath123" target="_blank" class="contact-link">
                  <img src="/images/devops_images/Git Hub.png" alt="GitHub" style="width:20px;height:20px;object-fit:contain;">
                  <span>github.com/Saisharath123</span>
                </a>
                <a href="https://hub.docker.com/u/saisarath14" target="_blank" class="contact-link">
                  <img src="/images/devops_images/docker.png" alt="DockerHub" style="width:20px;height:20px;object-fit:contain;">
                  <span>Docker Hub: saisarath14</span>
                </a>
                <a href="https://www.urbanpro.com/hyderabad/sai-n-aws-devops-trainer-with-10-years-of-it-experience-and-5-years-in-real-time-cloud-projects" target="_blank" class="contact-link">
                  <img src="{{ url_for('image_file', filename='urbanpro_logo.jpg') }}" alt="UrbanPro" style="width:20px;height:20px;object-fit:contain;">
                  <span>UrbanPro Profile</span>
                </a>
              </div>
            </div>

            <!-- Main Content -->
            <div class="profile-main">
              
              <!-- Bio -->
              <div class="bio-card">
                <div class="bio-header">Hello, I am Sai.</div>
                <div class="bio-text">
                  <strong>Cloud Enthusiast</strong> and <strong>Platform Engineer</strong> with <strong>8+ years of IT experience</strong>, specializing in <strong>Cloud</strong>, <strong>DevOps</strong>, and <strong>Kubernetes-based platforms</strong>. Passionate about hands-on learning through <strong>real-time labs</strong> and <strong>industry-grade projects</strong>.
                  <br><br>
                  Skilled in building <strong>scalable</strong>, <strong>highly available systems</strong> using <strong>Kubernetes</strong>, <strong>CI/CD (GitHub Actions)</strong>, <strong>GitOps</strong>, and <strong>Infrastructure as Code (Terraform/CloudFormation)</strong>. Experienced in <strong>AWS cloud architecture</strong>, <strong>automation</strong>, <strong>monitoring</strong>, and <strong>cost optimization</strong>.
                  <br><br>
                  Backed by a <strong>Master&rsquo;s research in cloud resource allocation</strong>, with strong expertise in <strong>scalability</strong>, <strong>optimization</strong>, and <strong>performance-driven architectures</strong>. Also provide <strong>freelance consulting</strong> to help organizations <strong>modernize</strong>, <strong>automate</strong>, and <strong>optimize</strong> their <strong>cloud infrastructure</strong>.
                </div>
              </div>

              <!-- Info Grid -->
              <div class="info-grid">
                <div class="info-card">
                  <div class="graphical-label">Teaching Areas</div>
                  <div class="tech-grid">
                    <a href="{{ url_for('course_detail', slug='aws') }}" class="tech-item" style="text-decoration:none;">
                      <img src="{{ url_for('image_file', filename='AWS.png') }}" alt="AWS" style="object-fit:contain; padding:6px;">
                      <span>AWS-SA</span>
                    </a>
                    <a href="{{ url_for('course_detail', slug='linux') }}" class="tech-item" style="text-decoration:none;">
                      <img src="{{ url_for('image_file', filename='linux.jpg') }}" alt="Linux" style="mix-blend-mode:multiply;">
                      <span>Linux</span>
                    </a>
                    <a href="{{ url_for('course_detail', slug='devops') }}" class="tech-item" style="text-decoration:none;">
                      <img src="{{ url_for('image_file', filename='devops.png') }}" alt="DevOps" style="object-fit:contain; padding:2px;">
                      <span>Multi-Cloud DevOps</span>
                    </a>
                    <a href="{{ url_for('course_detail', slug='spoken-english') }}" class="tech-item" style="text-decoration:none;">
                      <img src="{{ url_for('image_file', filename='37527b78-62d1-49a2-adad-0ae6d46cf44a.png') }}" alt="English">
                      <span>Spoken English</span>
                    </a>
                    <a href="{{ url_for('course_detail', slug='sdlc') }}" class="tech-item" style="text-decoration:none;">
                      <img src="{{ url_for('image_file', filename='SDLC.jpg') }}" alt="SDLC" style="mix-blend-mode:multiply; object-fit:contain; padding:2px;">
                      <span>SDLC</span>
                    </a>
                    <a href="{{ url_for('course_detail', slug='vibe-coding') }}" class="tech-item" style="text-decoration:none;">
                      <img src="{{ url_for('image_file', filename='vibe_coding.png') }}" alt="Vibe Coding">
                      <span>Vibe Coding</span>
                    </a>
                  </div>

                  <div class="info-label" style="margin-top:24px;">Available In</div>
                  <div class="lang-row">
                    <div class="lang-item">
                      <img src="{{ url_for('image_file', filename='flags/us.png') }}" class="flag-icon" alt="US">
                      <span>English</span>
                    </div>
                    <div class="lang-item">
                      <img src="{{ url_for('image_file', filename='flags/in.png') }}" class="flag-icon" alt="IN">
                      <span>Telugu</span>
                    </div>
                    <div class="lang-item">
                      <img src="{{ url_for('image_file', filename='flags/in.png') }}" class="flag-icon" alt="IN">
                      <span>Hindi</span>
                    </div>
                  </div>
                </div>
                <div class="info-card">
                  <div class="graphical-label">Services</div>
                  
                  <style>
                    #dynamic-services {position:relative;list-style:none;padding:0;margin:12px 0 0;min-height:320px;display:flex;flex-direction:column;justify-content:space-around;gap:12px;color:#193e83;font-size:clamp(17px,1.55vw,20px)}
                    #dynamic-services li {display:flex;flex-wrap:wrap;align-items:center;gap:2px .34em;padding-left:1.25em;position:relative;min-height:36px}
                    #dynamic-services .ink {overflow:visible;max-width:100%;height:auto;flex:none}
                    #dynamic-services .tick {position:absolute;top:3px;left:0;color:#168453}
                    #dynamic-services .grip {position:absolute;width:3.5em;height:3.5em;left:0;top:0;overflow:visible;pointer-events:none;z-index:3;transition:opacity 65ms;filter:drop-shadow(1px 2px 1px #48270a28)}
                    #dynamic-services .transcript {position:absolute;clip-path:inset(50%);height:1px;width:1px;overflow:hidden}
                  </style>
                  <ul id="dynamic-services">
                    <li>Online and Offline Classes Available (Hyderabad only)</li>
                    <li>Course Material</li>
                    <li>Resume Preparation</li>
                    <li>Online Profile Building</li>
                    <li>Mock Interviews</li>
                    <li>Complimentary Spoken English Classes</li>
                  </ul>
                  <template id="writing-grip">
                    <svg class="grip" aria-hidden="true" viewBox="0 0 70 70">
                  <defs>
                    <linearGradient id="palmTone" x2=".25" y2="1">
                      <stop stop-color="#ffdbb8"/><stop offset=".55" stop-color="#eaa271"/><stop offset="1" stop-color="#ac593c"/>
                    </linearGradient>
                    <linearGradient id="fingerTone" x2=".15" y2="1">
                      <stop stop-color="#ffdfbf"/><stop offset=".65" stop-color="#f4b486"/><stop offset="1" stop-color="#d17750"/>
                    </linearGradient>
                  </defs>
                  <g stroke="#985337" stroke-width=".65" stroke-linejoin="round">
                    <path fill="url(#palmTone)" d="M49 10L39 7Q31 10 25 7L14 2Q10 0 13 -4L24 -18Q33 -21 40 -13L50 -4Z"/>
                    <path fill="url(#fingerTone)" d="M28 3Q23 5 17 0L11 -4Q8 -8 13 -10L28 -7M30 6Q23 6 20 2"/>
                    <g transform="rotate(-49)" stroke="#835218" stroke-width=".5">
                      <path fill="#ffdda3" d="M0 0L9 -2.3V2.3Z"/>
                      <path fill="#232638" stroke="none" d="M0 0L3 -.86V.86Z"/>
                      <path fill="#ffbe21" d="M9 -2.3H50V2.3H9Q10 1 9 0Q10 -1 9 -2.3Z"/>
                      <path stroke="#fff190" stroke-width="1" d="M10 -1.3H49"/>
                      <path stroke="#c76b0a" stroke-width="1.2" d="M10 1.5H49"/>
                      <rect x="49" y="-2.3" width="6" height="4.6" rx="1.3" fill="#ed8580"/>
                      <path fill="#cbd5e1" stroke="#64748b" d="M46 -2.5H51V2.5H46Z"/>
                      <path stroke="#fff" d="M47 -2V2M50 -2V2"/>
                    </g>
                    <path fill="url(#fingerTone)" d="M39 -13Q34 -19 25 -21L17 -22Q14 -22 12 -19L7 -12Q5 -8 9 -7Q12 -6 15 -11L18 -15L25 -12L29 -8"/>
                    <path fill="#ffd8bd" d="M8 -11L11 -15Q15 -14 13 -11L10 -8Q7 -8 8 -11Z"/>
                    <path fill="url(#fingerTone)" d="M36 0Q29 1 24 -4L17 -11C13 -15 8 -10 11 -6L20 3Q25 8 32 7"/>
                    <path fill="#ffe0ca" d="M12 -7Q10 -10 14 -11L18 -8Q19 -6 16 -4Z"/>
                    <path fill="none" stroke="#bc714e" d="M21 -6L19 -3M23 -5L21 -2M19 -20L18 -17"/>
                    <path fill="#254772" stroke="#143051" d="M43 -9L54 -4L51 14L38 9Z"/>
                    <path fill="#e1edff" stroke="#64748b" d="M43 -9L46 -8L41 10L38 9Z"/>
                  </g>
                    </svg>
                  </template>
                  <script>
                  (() => {
                  const letters = {
                    A:[15,'M0 19 Q5 6 9 2 L13 19 M3 13 L12 12'],
                    B:[14,'M4 3 L2 19 M1 5 C15 -3 17 9 4 10 C18 8 14 21 2 19'],
                    C:[14,'M13 6 C15 -4 1 4 1 14 Q1 24 13 16'],
                    E:[13,'M12 3 L4 3 L2 19 L12 18 M3 11 L10 10'],
                    H:[15,'M4 2 L2 19 M14 2 L12 19 M2 11 L13 10'],
                    I:[9,'M2 3 L9 3 M6 3 L4 19 M0 19 L8 19'],
                    M:[19,'M1 19 L4 2 L8 15 L17 2 L16 19'],
                    O:[16,'M10 3 C3 1 -3 19 6 19 C15 20 19 1 9 3'],
                    P:[14,'M4 3 L2 19 M1 5 C16 -4 18 12 4 12'],
                    R:[15,'M4 3 L2 19 M1 5 C16 -4 18 11 4 11 L13 19'],
                    S:[14,'M13 5 C12 -1 1 4 3 8 C4 11 15 11 11 17 Q6 22 1 17'],
                    a:[11,'M9 11 C4 4 -3 20 4 19 Q7 19 9 9 Q7 22 11 18'],
                    b:[11,'M1 17 Q8 -4 4 3 Q-2 23 6 19 C13 15 10 5 3 12'],
                    c:[10,'M9 11 C6 4 -3 19 4 19 Q7 19 10 16'],
                    d:[12,'M9 11 C3 4 -3 21 5 19 Q9 18 11 2 Q6 23 12 17'],
                    e:[10,'M1 15 C12 13 9 5 4 10 C-3 18 4 22 10 16'],
                    f:[8,'M9 4 Q5 -4 3 13 L1 24 M0 10 L8 10'],
                    g:[11,'M9 11 C3 4 -3 20 4 19 Q8 18 9 9 C8 19 7 30 1 24 Q-1 21 10 17'],
                    h:[11,'M4 2 L1 19 C5 7 11 5 8 16 Q7 21 11 17'],
                    i:[5,'M3 10 Q0 22 5 17 M4 5 L4 5.6'],
                    k:[11,'M4 2 L1 19 M10 9 L3 15 L9 19'],
                    l:[6,'M1 15 C9 -3 2 -1 1 15 Q1 22 6 17'],
                    m:[17,'M2 9 L1 19 Q10 -1 7 19 Q16 -1 14 16 Q13 21 17 17'],
                    n:[11,'M2 9 L1 19 Q11 -1 8 16 Q7 21 11 17'],
                    o:[11,'M6 9 C0 9 -1 21 5 19 C11 18 11 8 6 9 Q6 13 11 12'],
                    p:[11,'M3 9 L0 25 M2 15 C9 0 15 18 3 19'],
                    r:[8,'M2 9 L1 19 Q3 8 8 10'],
                    s:[9,'M8 10 C5 6 -2 12 5 14 C12 17 4 21 1 18'],
                    t:[8,'M5 4 Q-1 25 8 17 M0 10 L8 9'],
                    u:[11,'M3 9 Q-2 29 9 9 Q6 23 11 17'],
                    v:[10,'M1 10 Q3 31 10 9'],
                    w:[16,'M1 10 Q1 29 8 10 Q9 29 15 9'],
                    y:[11,'M2 9 Q-1 28 9 9 C8 19 7 29 1 24 Q-1 21 10 17'],
                    '(':[7,'M7 2 Q-2 11 4 23'], ')':[7,'M3 2 Q9 12 0 23'],
                    '✓':[17,'M1 13 L6 18 L16 6']
                  };
                    const list = document.getElementById('dynamic-services');
                    const motion = matchMedia('(prefers-reduced-motion: reduce)');
                    if (motion.matches || !window.IntersectionObserver) return;
                    const rows = [...list.children];
                    if (rows.some(row => [...row.textContent].some(c => c !== ' ' && !letters[c]))) return;
                    const hand = document.getElementById('writing-grip').content.firstElementChild.cloneNode(true);
                    const svg = tag => document.createElementNS('http://www.w3.org/2000/svg', tag);
                    const strokes = [];
                    for (const row of rows) {
                      const label = document.createElement('span');
                      label.className = 'transcript';
                      label.textContent = row.textContent;
                      row.replaceChildren(label);
                      for (const word of ['✓', ...label.textContent.split(' ')]) {
                        const canvas = svg('svg');
                        canvas.setAttribute('class',word === '✓' ? 'ink tick' : 'ink');
                        canvas.setAttribute('aria-hidden','true');
                        canvas.setAttribute('fill','none');
                        canvas.setAttribute('stroke','currentColor');
                        canvas.setAttribute('stroke-width',word === '✓' ? '2.5' : '1.65');
                        canvas.setAttribute('stroke-linecap','round');
                        canvas.setAttribute('stroke-linejoin','round');
                        let x = 1;
                        for (const char of word) {
                          const [advance, data] = letters[char];
                          for (const part of data.split('M').slice(1)) {
                            const path = svg('path');
                            path.setAttribute('d','M'+part);
                            path.setAttribute('transform','translate('+x+' 0)');
                            canvas.append(path);
                            strokes.push({path,canvas,x,row});
                          }
                          x += advance + .55;
                        }
                        canvas.setAttribute('viewBox','0 0 '+x+' 28');
                        canvas.style.width = (x/20)+'em';
                        row.append(canvas);
                      }
                    }
                    for (const s of strokes) {
                      s.length = s.path.getTotalLength();
                      s.path.style.strokeDasharray = s.length+' '+(s.length+2);
                      s.path.style.strokeDashoffset = s.length;
                    }
                    const eraseSpeed = strokes.reduce((sum,s)=>sum+s.length,0)/6000;
                    let index=0, distance=0, previous=0, frame=0, pause=0;
                    let erasing=false;
                    function erase(dt) {
                      let remaining=dt*eraseSpeed;
                      while(index>=0 && remaining>0) {
                        const stroke=strokes[index];
                        const step=Math.min(remaining,stroke.length-distance);
                        distance+=step;
                        remaining-=step;
                        stroke.path.style.strokeDashoffset=distance;
                        if(distance<stroke.length) break;
                        distance=0;
                        index--;
                      }
                      if(index<0) {
                        index=0;
                        erasing=false;
                        pause=450;
                      }
                    }
                    function draw(now) {
                      const dt = previous ? Math.min(45,now-previous) : 0;
                      previous = now;
                      if(erasing) {
                        if(pause>0) pause-=dt;
                        else erase(dt);
                        frame=requestAnimationFrame(draw);
                        return;
                      }
                      const s = strokes[index];
                      if (pause>0) {
                        pause -= dt;
                        hand.style.opacity='0';
                        hand.style.transform=hand.style.transform.split(' translateY')[0]+' translateY(-5px)';
                      } else {
                        hand.style.opacity='1';
                        if(hand.parentNode!==s.row) s.row.append(hand);
                        distance = Math.min(s.length,distance+dt*.48);
                        const point = s.path.getPointAtLength(distance);
                        const box = s.canvas.getBoundingClientRect(), origin = s.row.getBoundingClientRect();
                        const scale = box.height/28;
                        const x = box.left-origin.left+(s.x+point.x)*scale;
                        const y = box.top-origin.top+point.y*scale;
                        hand.style.transformOrigin='0 0';
                        hand.style.transform='translate('+x+'px,'+y+'px) rotate('+(x/origin.width*7-3+point.y*.12)+'deg) scale('+Math.min(1,(window.innerWidth-origin.left-x-3)/55)+')';
                        s.path.style.strokeDashoffset=s.length-distance;
                        if(distance>=s.length) {
                          distance=0;
                          index++;
                          if(index===strokes.length) {
                            hand.remove();
                            erasing=true;
                            index=strokes.length-1;
                            pause=4000;
                            frame=requestAnimationFrame(draw);
                            return;
                          }
                          if(strokes[index].canvas!==s.canvas) pause=strokes[index].row===s.row?90:220;
                        }
                      }
                      frame=requestAnimationFrame(draw);
                    }
                    const observer = new IntersectionObserver(([entry])=>{
                      cancelAnimationFrame(frame);
                      previous=0;
                      if(entry.isIntersecting) frame=requestAnimationFrame(draw);
                    });
                    observer.observe(list);
                    motion.addEventListener('change',()=>{
                      observer.disconnect();
                      cancelAnimationFrame(frame);
                      hand.remove();
                      for(const s of strokes) s.path.style.strokeDashoffset=0;
                    });
                  })();
                  </script>

                </div>
              </div>

              <!-- Certifications -->
              <div>
                <div class="section-title">
                  <img src="{{ url_for('image_file', filename='cert_header_logo.png') }}" style="width:28px;height:auto;" alt="Cert Icon">
                  Certifications
                </div>
                <div class="cert-grid">
                  <!-- AWS Badge -->
                  <div class="cert-card">
                    <img class="cert-img" src="https://images.credly.com/size/340x340/images/0e284c3f-5164-4b21-8660-0d84737941bc/image.png" alt="AWS Solutions Architect Associate">
                    <div class="cert-name">AWS Certified<br>Solutions Architect Associate</div>
                  </div>
                  <!-- GCP Badge -->
                  <div class="cert-card">
                    <img class="cert-img" src="{{ url_for('image_file', filename='gcp_cloud_engineer.png') }}" alt="GCP Associate Cloud Engineer">
                    <div class="cert-name">Google Cloud<br>Associate Cloud Engineer</div>
                  </div>
                  <!-- Adobe Photoshop -->
                  <div class="cert-card">
                    <img class="cert-img" src="{{ url_for('image_file', filename='photoshop.svg') }}" alt="Adobe Photoshop">
                    <div class="cert-name">Adobe Photoshop</div>
                  </div>
                  <!-- IELTS -->
                  <div class="cert-card">
                    <img class="cert-img" src="{{ url_for('image_file', filename='ielts_v2_transparent.png') }}" alt="IELTS">
                    <div class="cert-name">IELTS</div>
                  </div>
                  <!-- CELPIP -->
                  <div class="cert-card">
                    <img class="cert-img" src="{{ url_for('image_file', filename='celpip_logo.png') }}" alt="CELPIP">
                    <div class="cert-name">CELPIP</div>
                  </div>
                  <!-- Duolingo -->
                  <div class="cert-card">
                    <img class="cert-img" src="{{ url_for('image_file', filename='duolingo.svg') }}" alt="Duolingo">
                    <div class="cert-name">Duolingo</div>
                  </div>
                </div>
              </div>
          </div>
        """
        return render_page_func(profile_html, active="profile")
