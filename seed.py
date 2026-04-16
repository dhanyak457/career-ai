import json
from database import db
from models import Career, Mentor

CAREERS_DATA = [
  {
    "name":"Software Engineer","icon":"💻","category":"Technology",
    "description":"Design, build and maintain software applications and systems. One of the most in-demand and well-paying careers globally, with opportunities across every industry.",
    "salary_range":"₹6–25 LPA","salary_min":600000,"salary_max":2500000,
    "job_growth":"Very High","demand_level":"Very High",
    "work_type":"Remote / Hybrid","degree_needed":"B.Tech / BCA / B.Sc CS","avg_years_exp":2,
    "tags":["tech","stem","analytical","salary","innovation","corporate","remote"],
    "skills":["Python / Java / C++","Data Structures & Algorithms","Web Development (React/Node)","Git & GitHub","SQL & Databases","System Design","REST APIs","Cloud Basics (AWS/GCP)"],
    "roadmap":[
      {"title":"Learn programming fundamentals","desc":"Master Python or Java — variables, loops, OOP, file handling"},
      {"title":"Study Data Structures & Algorithms","desc":"Arrays, trees, graphs, sorting — essential for top-company interviews"},
      {"title":"Build 3+ portfolio projects","desc":"Real projects on GitHub: a web app, an API, and a data project"},
      {"title":"Learn a web framework","desc":"React (frontend) or Django/Node (backend) — pick one and go deep"},
      {"title":"Internship in final year","desc":"6-month internship gives you real experience and often converts to full-time"},
      {"title":"Crack placements","desc":"LeetCode daily, mock interviews, apply via LinkedIn, Naukri, and campus"}
    ],
    "courses":[
      {"name":"CS50 by Harvard","platform":"edX – Free"},
      {"name":"Full Stack Web Dev Bootcamp","platform":"Udemy – ₹499"},
      {"name":"DSA Masterclass","platform":"GeeksForGeeks / LeetCode"},
      {"name":"The Odin Project","platform":"Free, project-based"}
    ],
    "top_companies":["Google","Microsoft","Amazon","Infosys","Wipro","Razorpay","Zepto","Swiggy"],
    "resume_tips":[
      "Lead with a strong technical skills section listing languages and frameworks",
      "Quantify project impact: 'Reduced load time by 40%' beats 'improved performance'",
      "Include GitHub link with active, well-documented repositories",
      "List certifications: AWS, Google Cloud, Meta Front-End Certificate add credibility",
      "Keep to 1 page for freshers — recruiters spend 6 seconds on first scan"
    ],
    "interview_tips":[
      "Practice 2 LeetCode problems daily for 3 months before placements",
      "Study system design basics: load balancers, databases, caching, APIs",
      "Prepare STAR-format answers for behavioral questions",
      "Know your projects deeply — be ready to explain every line",
      "Research the company's tech stack and mention it in your answers"
    ],
    "related_careers":["Data Scientist","DevOps Engineer","Mobile App Developer","Cybersecurity Analyst"]
  },
  {
    "name":"Data Scientist","icon":"📊","category":"Technology",
    "description":"Extract insights from large datasets using machine learning, statistics and visualization to help organizations make smarter, data-driven decisions.",
    "salary_range":"₹8–30 LPA","salary_min":800000,"salary_max":3000000,
    "job_growth":"Very High","demand_level":"Very High",
    "work_type":"Hybrid / Remote","degree_needed":"B.Tech / B.Sc Stats / MBA","avg_years_exp":2,
    "tags":["stem","tech","research","analytical","innovation","salary","academic"],
    "skills":["Python (Pandas, NumPy)","Machine Learning (Scikit-learn)","SQL","Statistics & Probability","Data Visualization (Tableau)","Deep Learning (TensorFlow)","Feature Engineering","A/B Testing"],
    "roadmap":[
      {"title":"Python & statistics basics","desc":"NumPy, Pandas, probability, hypothesis testing"},
      {"title":"Machine learning fundamentals","desc":"Linear/logistic regression, decision trees, clustering with Scikit-learn"},
      {"title":"Data visualization","desc":"Matplotlib, Seaborn, Tableau, Power BI dashboards"},
      {"title":"Kaggle competitions","desc":"Build portfolio with real competition notebooks — aim for top 20%"},
      {"title":"Deep learning basics","desc":"Neural networks, CNNs with TensorFlow or PyTorch"},
      {"title":"Apply as Data Analyst first","desc":"DA → Data Scientist → ML Engineer is the standard India pathway"}
    ],
    "courses":[
      {"name":"Machine Learning Specialization","platform":"Andrew Ng – Coursera"},
      {"name":"Data Science Bootcamp","platform":"Udemy – Jose Portilla"},
      {"name":"Kaggle Learn Courses","platform":"Free, hands-on"},
      {"name":"Fast.ai Deep Learning","platform":"Free, practical"}
    ],
    "top_companies":["Google","Meta","Flipkart","Amazon","PhonePe","Razorpay","Mu Sigma","Fractal Analytics"],
    "resume_tips":[
      "List Kaggle rank and competition results prominently",
      "Show end-to-end projects: data collection → model → deployment",
      "Mention specific algorithms used and why you chose them",
      "Add links to Jupyter notebooks or Kaggle profiles",
      "Include metrics: 'Achieved 94% accuracy on XYZ dataset'"
    ],
    "interview_tips":[
      "Be ready to explain ML algorithms intuitively, not just mathematically",
      "Practice SQL window functions and complex joins",
      "Prepare for statistics questions: p-values, confidence intervals, distributions",
      "Explain your Kaggle/project notebooks line by line",
      "Study A/B testing design and analysis — asked at every product company"
    ],
    "related_careers":["Software Engineer","Business Analyst","ML Engineer","Data Engineer"]
  },
  {
    "name":"UX / Product Designer","icon":"🎨","category":"Design",
    "description":"Design digital products that are intuitive, accessible and delightful. You bridge user needs and business goals, shaping how millions of people experience software.",
    "salary_range":"₹5–18 LPA","salary_min":500000,"salary_max":1800000,
    "job_growth":"High","demand_level":"High",
    "work_type":"Remote / Hybrid","degree_needed":"Any degree + UX courses","avg_years_exp":1,
    "tags":["arts","creative","communication","people","innovation","remote","balance"],
    "skills":["Figma / Adobe XD","User Research Methods","Wireframing","Prototyping","Usability Testing","Information Architecture","HTML/CSS basics","Design Systems"],
    "roadmap":[
      {"title":"Design fundamentals","desc":"Typography, color theory, grid systems, visual hierarchy — the building blocks"},
      {"title":"Master Figma","desc":"Industry-standard tool for design, prototyping and developer handoff"},
      {"title":"Learn user research","desc":"User interviews, surveys, usability tests, empathy mapping, personas"},
      {"title":"Build 3 UX case studies","desc":"Document full design process: problem → research → wireframe → prototype → test"},
      {"title":"Freelance or join agency","desc":"Build real-client experience and a portfolio that stands out"},
      {"title":"Move to product companies","desc":"Target startups, then scale-ups — growth is faster than agencies"}
    ],
    "courses":[
      {"name":"Google UX Design Certificate","platform":"Coursera – Industry recognized"},
      {"name":"Figma UI/UX Masterclass","platform":"YouTube / Udemy"},
      {"name":"Interaction Design Foundation","platform":"IDF.org – Affordable"},
      {"name":"DesignCode iOS/Web Design","platform":"designcode.io"}
    ],
    "top_companies":["Google","Razorpay","Swiggy","Zomato","CRED","Meesho","Atlassian","thoughtbot"],
    "resume_tips":[
      "Portfolio website is more important than a resume — make it stunning",
      "Write detailed case studies showing your thinking process, not just visuals",
      "Include user research findings and how they changed your design decisions",
      "Show before/after comparisons with measurable improvements",
      "List design tools: Figma, FigJam, Maze, Hotjar, Lottie — specifics matter"
    ],
    "interview_tips":[
      "Walk through case studies out loud — hiring managers want to see your thinking",
      "Prepare for design challenges: redesign a common app in 30 minutes",
      "Know basic accessibility principles: WCAG, ARIA, color contrast ratios",
      "Be ready to critique existing products constructively",
      "Ask smart questions about the design team's process and tools"
    ],
    "related_careers":["Product Manager","Frontend Developer","Motion Designer","Brand Designer"]
  },
  {
    "name":"Doctor / Healthcare","icon":"🏥","category":"Healthcare",
    "description":"Diagnose and treat patients, contribute to public health and advance medical science. One of the most respected and socially impactful careers.",
    "salary_range":"₹8–40 LPA","salary_min":800000,"salary_max":4000000,
    "job_growth":"Stable","demand_level":"Very High",
    "work_type":"On-site / Field","degree_needed":"MBBS + MD/MS","avg_years_exp":8,
    "tags":["research","empathy","people","impact","field","stem","academic"],
    "skills":["Clinical Diagnosis","Biology & Biochemistry","Patient Communication","Emergency Medicine","Medical Research","Pharmacology","Surgical Skills","Medical Ethics"],
    "roadmap":[
      {"title":"Clear NEET UG","desc":"Focus on Biology, Chemistry & Physics — target AIIMS, JIPMER or top state colleges"},
      {"title":"Complete MBBS","desc":"5.5 years including 1-year rotatory internship across departments"},
      {"title":"NEET PG & specialization","desc":"MD/MS in Surgery, Medicine, Pediatrics, Dermatology or your chosen field"},
      {"title":"Residency / DNB","desc":"3–4 years of structured hospital-based clinical training"},
      {"title":"Fellowship or super-specialization","desc":"DM/MCh or overseas fellowship for cutting-edge expertise"},
      {"title":"Practice or research","desc":"Government hospital, private hospital, own clinic, or medical research"}
    ],
    "courses":[
      {"name":"NEET Preparation","platform":"Aakash / Allen / Unacademy"},
      {"name":"Medical Biochemistry","platform":"NPTEL – IIT faculty – Free"},
      {"name":"Clinical Medicine Intro","platform":"Duke University, Coursera"},
      {"name":"Anatomy & Physiology","platform":"Khan Academy – Free"}
    ],
    "top_companies":["AIIMS","Apollo Hospitals","Fortis Healthcare","Narayana Health","Max Healthcare"],
    "resume_tips":[
      "List all clinical rotations and specializations with durations",
      "Mention research papers, case studies or publications if any",
      "Include volunteer medical camps and community health work",
      "List language skills — multilingual doctors are highly valued in India",
      "Keep a professional tone — use medical terminology appropriately"
    ],
    "interview_tips":[
      "Be prepared for clinical case scenarios and differential diagnosis questions",
      "Know current medical guidelines and recent journal updates in your specialty",
      "Demonstrate empathy and patient communication skills",
      "Discuss any complex cases you handled during internship",
      "For PG interviews, know the basics of evidence-based medicine"
    ],
    "related_careers":["Medical Researcher","Pharmacist","Health Tech Specialist","Public Health Officer"]
  },
  {
    "name":"Business Analyst","icon":"📈","category":"Business",
    "description":"Bridge business strategy and technology. Analyze data, map processes and deliver insights that drive decisions — a role that combines technical and business skills.",
    "salary_range":"₹5–20 LPA","salary_min":500000,"salary_max":2000000,
    "job_growth":"High","demand_level":"High",
    "work_type":"Hybrid / Office","degree_needed":"BBA / B.Tech / MBA","avg_years_exp":2,
    "tags":["commerce","analytical","communication","corporate","salary","leadership","tech"],
    "skills":["Excel & Power BI","SQL","JIRA / Confluence","Business Communication","Process Mapping (BPMN)","Requirements Gathering","Data Analysis","Agile / Scrum"],
    "roadmap":[
      {"title":"Master Excel & SQL","desc":"Pivot tables, VLOOKUP, SQL queries — used every single day as a BA"},
      {"title":"Understand business fundamentals","desc":"Finance basics, product thinking, process mapping with BPMN notation"},
      {"title":"Learn Agile & project tools","desc":"JIRA, Confluence, Trello — most product companies use Agile / Scrum"},
      {"title":"Get certified","desc":"CBAP, PMI-PBA, or Scrum certifications significantly boost your profile"},
      {"title":"Internship in IT or banking","desc":"IT companies, banks, e-commerce or consulting firms are top recruiters"},
      {"title":"Grow to Product Manager","desc":"BA → Senior BA → Product Manager is the most natural career progression"}
    ],
    "courses":[
      {"name":"Business Analysis Fundamentals","platform":"Udemy"},
      {"name":"SQL for Data Analysis","platform":"Mode Analytics – Free"},
      {"name":"Power BI Complete Course","platform":"Microsoft Learn – Free"},
      {"name":"Agile & Scrum Certification","platform":"Coursera / LinkedIn Learning"}
    ],
    "top_companies":["TCS","Accenture","Deloitte","HDFC Bank","Amazon","McKinsey","Bain","BCG"],
    "resume_tips":[
      "Highlight process improvement results with numbers: 'Reduced onboarding time by 30%'",
      "List tools: JIRA, Confluence, Tableau, SQL, Power BI — be specific",
      "Include stakeholder management and cross-functional project experience",
      "Show domain expertise: BFSI, e-commerce, healthcare BA roles are specialized",
      "Add certifications prominently in header or skills section"
    ],
    "interview_tips":[
      "Prepare STAR stories about requirement gathering and stakeholder conflicts",
      "Practice SQL window functions — common in BA technical rounds",
      "Know how to explain a BPMN process diagram clearly",
      "Be ready for case studies about business process improvement",
      "Show that you can translate business language to technical requirements and back"
    ],
    "related_careers":["Product Manager","Data Analyst","Project Manager","Management Consultant"]
  },
  {
    "name":"Teacher / Educator","icon":"🎓","category":"Education",
    "description":"Shape the next generation by teaching, mentoring and creating learning experiences. An incredibly impactful career with strong job security and work-life balance.",
    "salary_range":"₹3–12 LPA","salary_min":300000,"salary_max":1200000,
    "job_growth":"Stable","demand_level":"High",
    "work_type":"On-site","degree_needed":"Graduation + B.Ed","avg_years_exp":1,
    "tags":["humanities","communication","empathy","people","impact","balance","academic"],
    "skills":["Subject Expertise","Lesson Planning","Classroom Management","Assessment Design","Ed-tech Tools","Communication","Patience","Curriculum Development"],
    "roadmap":[
      {"title":"Complete graduation","desc":"In your subject of choice — English, Math, Science, History, etc."},
      {"title":"B.Ed degree","desc":"2-year Bachelor of Education — mandatory for school teaching in India"},
      {"title":"Clear TET / CTET","desc":"Teacher eligibility tests required for government school recruitment"},
      {"title":"Student teaching internship","desc":"Practical classroom experience during B.Ed — treat it seriously"},
      {"title":"Apply for positions","desc":"Government schools (stable), private schools (better pay), coaching centers"},
      {"title":"Specialize or move to higher ed","desc":"M.Ed, Ph.D or specialized certifications for college teaching or EdTech"}
    ],
    "courses":[
      {"name":"B.Ed Program","platform":"Local university — 2-year degree"},
      {"name":"Educational Psychology","platform":"NPTEL – Free, IIT faculty"},
      {"name":"Teaching with Technology","platform":"Coursera – Free to audit"},
      {"name":"Effective Teaching Practices","platform":"edX – HarvardX"}
    ],
    "top_companies":["CBSE Schools","Kendriya Vidyalaya","BYJU's","Unacademy","Vedantu","Allen","Aakash"],
    "resume_tips":[
      "List subject specializations and grade levels taught",
      "Include measurable outcomes: 'Average student score improved from 65% to 82%'",
      "Highlight use of modern teaching tools: Google Classroom, Kahoot, Padlet",
      "Add co-curricular activities organized: science fairs, debates, sports",
      "Mention parent-teacher interaction and community engagement"
    ],
    "interview_tips":[
      "Prepare a sample lesson plan for 40 minutes — often asked in demo classes",
      "Know NCERT curriculum deeply for the subject and grades you're applying for",
      "Discuss your classroom management strategies with specific examples",
      "Show enthusiasm for student development, not just subject knowledge",
      "Be ready to teach a micro-lesson to the interview panel"
    ],
    "related_careers":["EdTech Content Creator","School Counselor","Curriculum Designer","Corporate Trainer"]
  },
  {
    "name":"Civil Engineer","icon":"🏗️","category":"Engineering",
    "description":"Design and oversee infrastructure that serves society — roads, bridges, dams, buildings and water systems. A foundational engineering career with global demand.",
    "salary_range":"₹4–15 LPA","salary_min":400000,"salary_max":1500000,
    "job_growth":"Moderate","demand_level":"High",
    "work_type":"On-site / Office","degree_needed":"B.Tech Civil Engineering","avg_years_exp":2,
    "tags":["stem","analytical","field","corporate","impact","leadership"],
    "skills":["AutoCAD","STAAD Pro / ETABS","Structural Analysis","Project Management","Material Science","Surveying","Building Codes","MS Project"],
    "roadmap":[
      {"title":"B.Tech Civil Engineering","desc":"4-year degree — focus on structural, geotechnical and transportation electives"},
      {"title":"Learn AutoCAD & STAAD Pro","desc":"Industry-standard design tools — get certified during college itself"},
      {"title":"Site internship","desc":"Field experience at a construction site teaches what no classroom can"},
      {"title":"GATE exam for PSU jobs","desc":"Score 700+ for BHEL, ONGC, NHAI, government department recruitment"},
      {"title":"Join infrastructure firm or contractor","desc":"L&T, AECOM, Shapoorji, or government PWD are top entry points"}
    ],
    "courses":[
      {"name":"AutoCAD Complete Course","platform":"Udemy – ₹499"},
      {"name":"Structural Engineering","platform":"NPTEL – Free"},
      {"name":"PMP – Project Management","platform":"PMI / Coursera"},
      {"name":"Building Information Modeling","platform":"Autodesk Learn – Free"}
    ],
    "top_companies":["L&T Construction","NHAI","AECOM","Shapoorji Pallonji","DLF","RITES","IRCON"],
    "resume_tips":[
      "List software skills prominently: AutoCAD, STAAD Pro, ETABS, Revit",
      "Include site experience hours and types of construction projects",
      "Mention GATE score if above 500 — valued for PSU applications",
      "Add any QS (quantity surveying) or project management exposure",
      "List relevant technical electives and mini-projects"
    ],
    "interview_tips":[
      "Review IS codes for the domain you're applying to: IS 456, IS 800, etc.",
      "Be ready to explain structural design concepts with sketches",
      "Discuss site safety practices and quality control procedures",
      "Show knowledge of project scheduling tools: MS Project, Primavera",
      "GATE technical questions focus on mechanics of solids, fluid mechanics, structures"
    ],
    "related_careers":["Urban Planner","Project Manager","Environmental Engineer","Quantity Surveyor"]
  },
  {
    "name":"Content Creator / Journalist","icon":"✍️","category":"Media",
    "description":"Create compelling content across written, video and audio formats. Inform, educate and entertain audiences while building your own brand or working for media houses.",
    "salary_range":"₹3–15 LPA","salary_min":300000,"salary_max":1500000,
    "job_growth":"High","demand_level":"High",
    "work_type":"Remote / Freelance","degree_needed":"BA / B.Mass Comm","avg_years_exp":1,
    "tags":["humanities","arts","creative","communication","remote","balance","impact"],
    "skills":["Writing & Editing","SEO & Content Strategy","Video Production","Social Media Management","Research","Storytelling","Analytics (GA4)","Canva / Adobe"],
    "roadmap":[
      {"title":"Develop a writing habit","desc":"Write 500 words daily — blog, journal, newsletters, Twitter threads"},
      {"title":"Pick a niche","desc":"Tech, finance, health, lifestyle — niche creators earn 3x generalists"},
      {"title":"Learn SEO & digital marketing","desc":"Understand how content ranks and reaches audiences on Google and social"},
      {"title":"Build a portfolio of 10+ pieces","desc":"Quality published work matters more than a degree for media jobs"},
      {"title":"Freelance and intern","desc":"Build bylines at blogs, startups, or news sites — real clips are gold"},
      {"title":"Grow your own platform","desc":"YouTube, newsletter, podcast — own your audience for long-term income"}
    ],
    "courses":[
      {"name":"Creative Writing Specialization","platform":"Wesleyan, Coursera"},
      {"name":"Content Marketing Certification","platform":"HubSpot Academy – Free"},
      {"name":"Video Editing with Premiere Pro","platform":"Udemy – ₹499"},
      {"name":"SEO Fundamentals","platform":"Semrush Academy – Free"}
    ],
    "top_companies":["The Hindu","NDTV","Vice Media","BuzzFeed India","YourStory","Inc42","Scroll","The Wire"],
    "resume_tips":[
      "Portfolio > resume — link to your best published work immediately",
      "List monthly reach or follower count if it's impressive",
      "Show versatility: long-form articles, short videos, infographics, podcasts",
      "Mention brands or campaigns you've worked with as a freelancer",
      "Include SEO results: 'Article ranked #1 for keyword with 5K monthly searches'"
    ],
    "interview_tips":[
      "Bring 3 writing samples relevant to the publication's style",
      "Know the publication's editorial voice and recent coverage",
      "Pitch a story idea during the interview — shows initiative and fit",
      "Be ready for a live writing or editing test under time pressure",
      "Show curiosity: journalists who ask great questions get hired"
    ],
    "related_careers":["Social Media Manager","Copywriter","Video Producer","PR Specialist"]
  },
  {
    "name":"Product Manager","icon":"🚀","category":"Business",
    "description":"Own the vision, strategy and execution of a product. Work at the intersection of technology, business and design to build things people love.",
    "salary_range":"₹15–50 LPA","salary_min":1500000,"salary_max":5000000,
    "job_growth":"Very High","demand_level":"Very High",
    "work_type":"Hybrid","degree_needed":"Any degree + experience","avg_years_exp":4,
    "tags":["tech","analytical","leadership","innovation","salary","corporate","people"],
    "skills":["Product Strategy","Data Analysis","User Research","Roadmapping","Agile / Scrum","Stakeholder Management","A/B Testing","PRD Writing"],
    "roadmap":[
      {"title":"Build domain expertise first","desc":"Become a great engineer, designer, or analyst first — PMs need deep craft"},
      {"title":"Learn product fundamentals","desc":"Read 'Inspired' by Marty Cagan, 'Hooked', 'Continuous Discovery Habits'"},
      {"title":"Work on side projects","desc":"Launch something real — a Chrome extension, Notion template, or small app"},
      {"title":"Transition internally","desc":"Move from engineering/design into PM at your current company — easiest path"},
      {"title":"MBA or APM programs","desc":"IIM, ISB or company APM programs (Google, Microsoft, Flipkart) for freshers"},
      {"title":"Build a track record","desc":"PMs are hired on outcomes: 'Launched feature used by 1M users'"}
    ],
    "courses":[
      {"name":"Product Management Certification","platform":"Reforge / ProductHunt"},
      {"name":"PM Interview Preparation","platform":"Exponent – PM interviews"},
      {"name":"SQL for Product Managers","platform":"Mode Analytics – Free"},
      {"name":"Agile Product Management","platform":"Coursera – University of Virginia"}
    ],
    "top_companies":["Google","Meta","Flipkart","Amazon","Razorpay","CRED","Zepto","PhonePe"],
    "resume_tips":[
      "Lead with impact metrics: 'Launched feature that drove 25% revenue growth'",
      "Show cross-functional experience: worked with engineering, design, data, marketing",
      "Include both shipped products and killed experiments — both show judgment",
      "Mention company stage: early-stage PM experience is different from FAANG",
      "List tools: Amplitude, Mixpanel, Figma, JIRA, Notion, SQL — specifics signal experience"
    ],
    "interview_tips":[
      "Practice the CIRCLES method for product design questions",
      "Know how to estimate market size and do basic back-of-envelope math",
      "Prepare stories about a product you improved and measurable results",
      "Show your thinking on prioritization frameworks: RICE, MoSCoW, ICE",
      "Have a strong point of view on a product you use — and how you'd improve it"
    ],
    "related_careers":["Software Engineer","UX Designer","Business Analyst","Growth Manager"]
  },
  {
    "name":"Cybersecurity Analyst","icon":"🔐","category":"Technology",
    "description":"Protect organizations from digital threats. Identify vulnerabilities, respond to incidents and build systems that keep data and infrastructure safe.",
    "salary_range":"₹6–22 LPA","salary_min":600000,"salary_max":2200000,
    "job_growth":"Very High","demand_level":"Very High",
    "work_type":"Hybrid / Remote","degree_needed":"B.Tech / BCA + certifications","avg_years_exp":2,
    "tags":["tech","stem","analytical","innovation","salary","corporate","research"],
    "skills":["Network Security","Ethical Hacking","SIEM Tools","Penetration Testing","Python scripting","Incident Response","Cloud Security","Compliance (ISO 27001)"],
    "roadmap":[
      {"title":"Networking and OS fundamentals","desc":"TCP/IP, DNS, HTTP, Linux CLI — the foundation of all security work"},
      {"title":"Ethical hacking basics","desc":"Kali Linux, Metasploit, Burp Suite — start with TryHackMe and HackTheBox"},
      {"title":"Get CompTIA Security+","desc":"Most recognized entry-level cybersecurity certification globally"},
      {"title":"Specialize: offensive or defensive","desc":"Penetration tester (red team) vs SOC analyst (blue team) — pick your path"},
      {"title":"CEH or OSCP certification","desc":"CEH for corporate jobs, OSCP for serious penetration testing roles"},
      {"title":"Bug bounty programs","desc":"HackerOne, Bugcrowd — real bug reports = real credibility"}
    ],
    "courses":[
      {"name":"CompTIA Security+ Certification","platform":"CompTIA / Udemy"},
      {"name":"TryHackMe Learning Path","platform":"TryHackMe – Free/paid"},
      {"name":"Ethical Hacking Masterclass","platform":"Udemy – ₹499"},
      {"name":"Google Cybersecurity Certificate","platform":"Coursera – Beginner friendly"}
    ],
    "top_companies":["Wipro CyberDefense","IBM Security","Palo Alto Networks","Quick Heal","CERT-In","HCL","Deloitte"],
    "resume_tips":[
      "List certifications first: Security+, CEH, OSCP, CISSP carry huge weight",
      "Include CTF (Capture The Flag) competition results and rankings",
      "Link to your HackerOne or Bugcrowd profile with disclosed reports",
      "Show home lab experience: virtual networks, SIEM setup, intrusion detection",
      "Keep technical skills section very detailed — tools, frameworks, protocols"
    ],
    "interview_tips":[
      "Be ready to explain common attacks: SQL injection, XSS, phishing, MITM",
      "Walk through how you'd respond to a ransomware incident",
      "Know OSI model and where different attacks occur at each layer",
      "Explain the difference between symmetric and asymmetric encryption clearly",
      "Show curiosity: follow security blogs, CVE databases, and breach reports"
    ],
    "related_careers":["Software Engineer","Network Engineer","Cloud Architect","Digital Forensics Analyst"]
  }
]

MENTORS_DATA = [
  {"name":"Priya Menon","title":"Senior Software Engineer","company":"Google","career_field":"Software Engineer","experience_years":8,"bio":"8 years at Google working on Search infrastructure. BITS Pilani grad, IIT Bombay alumna mentor. Helped 50+ students crack FAANG placements.","skills":["Python","System Design","DSA","Leadership"],"linkedin_url":"#","avatar_initials":"PM","avatar_color":"#6c5ce7","rating":4.9,"sessions_done":127,"availability":"Weekends"},
  {"name":"Arjun Sharma","title":"Data Science Lead","company":"Flipkart","career_field":"Data Scientist","experience_years":6,"bio":"Led data science at Flipkart's recommendation engine team. Kaggle Master. Ex-Mu Sigma. Passionate about mentoring fresh grads into data roles.","skills":["ML","Python","SQL","Statistics"],"linkedin_url":"#","avatar_initials":"AS","avatar_color":"#00b894","rating":4.8,"sessions_done":89,"availability":"Evenings"},
  {"name":"Sneha Rao","title":"UX Design Manager","company":"Razorpay","career_field":"UX / Product Designer","experience_years":7,"bio":"Design leader at Razorpay building fintech products used by 5M+ businesses. Mentor at Google Design Sprint workshops. NID Ahmedabad alumni.","skills":["Figma","User Research","Design Systems","Strategy"],"linkedin_url":"#","avatar_initials":"SR","avatar_color":"#fd79a8","rating":4.9,"sessions_done":63,"availability":"Weekends"},
  {"name":"Dr. Ramesh Kumar","title":"Consultant Cardiologist","company":"Apollo Hospitals","career_field":"Doctor / Healthcare","experience_years":15,"bio":"Cardiologist at Apollo with 15 years of experience. AIIMS Delhi graduate. Mentors NEET aspirants and MBBS students on specialty selection.","skills":["Cardiology","Clinical Skills","Research","Patient Care"],"linkedin_url":"#","avatar_initials":"RK","avatar_color":"#e17055","rating":5.0,"sessions_done":41,"availability":"Weekday evenings"},
  {"name":"Vikram Nair","title":"Product Manager","company":"CRED","career_field":"Product Manager","experience_years":5,"bio":"PM at CRED working on consumer financial products. IIM Bangalore grad. Ex-Swiggy. Runs a PM newsletter with 20K subscribers.","skills":["Product Strategy","Data","Roadmapping","Agile"],"linkedin_url":"#","avatar_initials":"VN","avatar_color":"#fdcb6e","rating":4.7,"sessions_done":92,"availability":"Weekends"},
  {"name":"Ananya Pillai","title":"Cybersecurity Engineer","company":"IBM Security","career_field":"Cybersecurity Analyst","experience_years":4,"bio":"Security engineer at IBM working on cloud threat detection. CEH and OSCP certified. Active on HackerOne with 50+ disclosed vulnerabilities.","skills":["Ethical Hacking","SIEM","Cloud Security","Python"],"linkedin_url":"#","avatar_initials":"AP","avatar_color":"#00cec9","rating":4.8,"sessions_done":54,"availability":"Evenings"}
]


def seed_all():
    from models import Career, Mentor
    if Career.query.count() == 0:
        for d in CAREERS_DATA:
            # fix typo in interview_tips key for some entries
            it = d.get("interview_tips") or d.get("interview_tips>") or []
            rt = d.get("resume_tips") or d.get("resume_tips>") or []
            c = Career(
                name=d["name"], icon=d["icon"], category=d["category"],
                description=d["description"], salary_range=d["salary_range"],
                salary_min=d["salary_min"], salary_max=d["salary_max"],
                job_growth=d["job_growth"], demand_level=d["demand_level"],
                work_type=d["work_type"], degree_needed=d["degree_needed"],
                avg_years_exp=d["avg_years_exp"],
                tags=json.dumps(d["tags"]),
                skills=json.dumps(d["skills"]),
                roadmap=json.dumps(d["roadmap"]),
                courses=json.dumps(d["courses"]),
                top_companies=json.dumps(d["top_companies"]),
                resume_tips=json.dumps(rt),
                interview_tips=json.dumps(it),
                related_careers=json.dumps(d.get("related_careers",[])),
            )
            db.session.add(c)
        db.session.commit()
        print(f"Seeded {len(CAREERS_DATA)} careers")

    if Mentor.query.count() == 0:
        for d in MENTORS_DATA:
            m = Mentor(
                name=d["name"], title=d["title"], company=d["company"],
                career_field=d["career_field"], experience_years=d["experience_years"],
                bio=d["bio"], skills=json.dumps(d["skills"]),
                linkedin_url=d["linkedin_url"], avatar_initials=d["avatar_initials"],
                avatar_color=d["avatar_color"], rating=d["rating"],
                sessions_done=d["sessions_done"], availability=d["availability"]
            )
            db.session.add(m)
        db.session.commit()
        print(f"Seeded {len(MENTORS_DATA)} mentors")
