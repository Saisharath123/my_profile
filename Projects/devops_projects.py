from flask import url_for
import json

from html import escape

# Only one diagram is mounted in the project modal at a time.
_ICONS = {
    'git': 'M6 3v12m0 0a3 3 0 1 0 .1 0M6 13Q18 13 18 8M18 8a3 3 0 1 0 -.1 0',
    'run': 'M12 2a10 10 0 1 0 .1 0M10 8l6 4-6 4z',
    'box': 'M12 2L2 7v10l10 5 10-5V7zM2 7l10 5 10-5M12 12v10M7 4.5l10 5',
    'sync': 'M3 10a9 9 0 0 1 16-4l2 3m0-6v6h-6M21 14A9 9 0 0 1 5 18l-2-3m0 6v-6h6',
    'cluster': 'M9 2h6v6H9zM2 16h7v6H2zM15 16h7v6h-7zM12 8v4M5.5 16v-4h13v4',
    'check': 'M12 2l9 4v6q0 6-9 10-9-4-9-10V6zM8 12l3 3 5-6',
    'route': 'M2 12h6q4 0 4-4V6h9m-4-4 4 4-4 4M8 12q4 0 4 4v2h9m-4-4 4 4-4 4',
    'user': 'M12 3a4 4 0 1 0 .1 0M4 21v-2a8 6 0 0 1 16 0v2z',
    'data': 'M3 6a9 4 0 1 0 18 0 9 4 0 1 0-18 0M3 6v12a9 4 0 0 0 18 0V6M3 12a9 4 0 0 0 18 0',
    'pulse': 'M1 12h5l4-9 4 18 4-9h5',
    'mail': 'M2 5h20v14H2zM2 6l10 8L22 6',
}
_COLORS = dict(blue='#1d4ed8', teal='#047766', purple='#6d42c7', gold='#ad5109', gray='#64748b')


def _diagram(title, nodes, edges, height=320):
    # Nodes use centre coordinates. Paths end at the destination border.
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" class="arch-svg" viewBox="0 0 900 {height}" role="img" aria-label="{escape(title)}">',
           f'<title>{escape(title)}</title><defs>']
    for key, color in _COLORS.items():
        out.append(f'<marker id="dv-{key}" markerWidth="9" markerHeight="10" refX="9" refY="5" orient="auto" markerUnits="userSpaceOnUse"><path d="M0 0L9 5 0 10Z" fill="{color}"/></marker>')
    out.append('</defs>')
    for path, tone, *label in edges:
        color = _COLORS[tone]
        style = 'stroke-dasharray="6 6"' if tone == 'gray' else ''
        out.append(f'<path d="{path}" fill="none" stroke="{color}" stroke-width="2.4" {style} marker-end="url(#dv-{tone})"/>')
        if tone != 'gray':
            out.append(f'<path class="dv-signal" d="{path}" fill="none" stroke="white" stroke-width="1.6" stroke-dasharray="5 55"/>')
        if label:
            x, y, text = label
            out.append(f'<text x="{x}" y="{y}" font-size="14" font-weight="600" fill="{color}" stroke="#f8fbff" stroke-width="5" paint-order="stroke">{escape(text)}</text>')
    for x, y, icon, name, detail, tone in nodes:
        color = _COLORS[tone]
        out.append(f"""
        <g transform="translate({x} {y})">
          <rect x="-72" y="-46" width="144" height="100" rx="15" fill="#0f3261" opacity=".07"/>
          <rect x="-72" y="-50" width="144" height="100" rx="15" fill="white" stroke="{color}" stroke-opacity=".32" stroke-width="1.5"/>
          <rect x="-18" y="-42" width="36" height="36" rx="11" fill="{color}" fill-opacity=".10"/>
          <path transform="translate(-12 -36)" d="{_ICONS[icon]}" stroke="{color}" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.9" fill="none"/>
          <text y="15" font-size="16" font-weight="700" fill="#112844">{escape(name)}</text>
          <text y="36" font-size="14" font-weight="600" fill="{color}">{escape(detail)}</text>
        </g>""")
    return ''.join(out) + '</svg>'


SVG_GITOPS = _diagram('GitHub Actions publishes to ECR and updates Git. Argo CD syncs EKS, which pulls the image.', [
    (110,80,'git','App repo','Source code','blue'),
    (450,80,'run','Actions','Build image','purple'),
    (790,80,'box','Amazon ECR','Image registry','gold'),
    (110,240,'git','Config repo','Image tag','blue'),
    (450,240,'sync','Argo CD','Reconcile','purple'),
    (790,240,'cluster','Amazon EKS','Workloads','teal'),
], [
    ('M182 80H378','blue',280,68,'Push'),
    ('M522 80H718','purple',620,68,'Publish'),
    ('M450 130V149Q450 160 439 160H121Q110 160 110 171V190','blue',280,165,'Update tag'),
    ('M182 240H378','blue',280,228,'Desired state'),
    ('M522 240H718','purple',620,228,'Sync'),
    ('M790 130V190','gold',834,165,'Image'),
])

SVG_PIPELINE = _diagram('Source to build, test, registry and deployment', [
    (90,100,'git','Git','Source','blue'),
    (270,100,'run','Actions','Build','purple'),
    (450,100,'check','Tests','PyTest / Jest','teal'),
    (630,100,'box','Amazon ECR','Publish','gold'),
    (810,100,'cluster','Amazon EKS','Deploy','blue'),
], [(f'M{x} 100h36','blue') for x in (162,342,522,702)], 200)

SVG_MULTI_ENV = _diagram('Argo CD syncs isolated environments using Kustomize overlays', [
    (160,190,'sync','Argo CD','ApplicationSet','purple'),
    (730,70,'cluster','Development','Auto-sync','teal'),
    (730,190,'cluster','Staging','Stage overlay','blue'),
    (730,310,'cluster','Production','Approval gate','gold'),
], [
    ('M232 190H340Q360 190 360 170V90Q360 70 380 70H658','teal',515,58,'Dev overlay'),
    ('M232 190H658','blue',515,178,'Stage overlay'),
    ('M232 190H340Q360 190 360 210V290Q360 310 380 310H658','gold',515,298,'Prod overlay'),
],380)

SVG_IRSA = _diagram('An EKS pod uses a service account and OIDC to assume an IAM role for S3 access', [
    (105,85,'cluster','EKS pod','Workload','blue'),
    (390,85,'user','Kubernetes','Service account','purple'),
    (700,85,'check','IAM role','OIDC trust','gold'),
    (700,245,'data','Amazon S3','Bucket','teal'),
], [
    ('M177 85H318','blue',248,73,'Uses'),
    ('M462 85H628','purple',545,73,'Web identity'),
    ('M105 135V161Q105 177 121 177H520Q540 177 540 157V133Q540 118 556 118H628','blue',320,182,'Assume role via STS'),
    ('M700 135V195','teal',779,170,'Allows access'),
],330)
SVG_BLUE_GREEN = _diagram('EKS blue-green deployment. ALB sends live traffic to blue until green is promoted.', [
    (105,160,'sync','Argo Rollouts','EKS cluster','purple'),
    (405,160,'route','AWS ALB','Ingress','gold'),
    (775,80,'cluster','Blue · v1','Live traffic','blue'),
    (775,240,'cluster','Green · v2','Idle / test','teal'),
], [
    ('M177 160H333','purple',255,148,'Switch target'),
    ('M477 145H535Q550 145 550 130V95Q550 80 565 80H703','blue',626,68,'Active'),
    ('M477 175H535Q550 175 550 190V225Q550 240 565 240H703','gray',626,228,'On promotion'),
])

SVG_TF_GITOPS = _diagram('Developer pushes to Git. Actions runs Terraform to provision EKS and bootstrap Argo CD.', [
    (90,85,'user','Developer','Infrastructure','blue'),
    (270,85,'git','Git','Repository','blue'),
    (450,85,'run','Actions','Plan / apply','purple'),
    (670,85,'box','Terraform','VPC / IAM','purple'),
    (360,255,'sync','Argo CD','App sync','teal'),
    (790,255,'cluster','Amazon EKS','Cluster','blue'),
], [
    ('M162 85H198','blue'),('M342 85H378','blue'),('M522 85H598','purple'),
    ('M742 85H775Q790 85 790 100V205','purple',840,162,'Create'),
    ('M670 135V155Q670 170 655 170H375Q360 170 360 185V205','purple',515,175,'Bootstrap'),
    ('M432 255H718','teal',570,243,'Deploy workloads'),
],340)

SVG_MONOREPO = _diagram('Monorepo path filtering triggers only the changed service and its Argo CD application', [
    (x,y,icon,name,detail,'blue' if i==0 else 'gray')
    for i, (key,y) in enumerate(zip('ABC',(70,190,310)))
    for x,icon,name,detail in [
        (115,'git','Service '+key,'Monorepo'),
        (450,'sync','App '+key,'Argo CD'),
        (785,'cluster','Workload '+key,'Shared cluster'),
    ]
], [
    (f'M{x} {y}h191', 'blue' if i==0 else 'gray',x+95,y-12,
     label if i==0 else 'Unchanged')
    for i,y in enumerate((70,190,310))
    for x,label in [(187,'Path matched'),(522,'Selective sync')]
],380)

SVG_DR_GITOPS = _diagram('Route 53 routes users to the US primary or EU standby. Both clusters sync from Git.', [
    (90,160,'user','Users','Requests','blue'),
    (290,160,'route','Route 53','Health checks','gold'),
    (570,80,'cluster','Primary · US','Active','teal'),
    (570,240,'cluster','Recovery · EU','Standby','gray'),
    (810,160,'git','Git config','Shared state','purple'),
], [
    ('M162 160H218','blue'),
    ('M362 145H383Q396 145 396 132V93Q396 80 409 80H498','teal',443,68,'Live'),
    ('M362 175H383Q396 175 396 188V227Q396 240 409 240H498','gray',445,228,'Failover'),
    ('M810 110V94Q810 80 796 80H642','purple',720,68,'Sync'),
    ('M810 210V226Q810 240 796 240H642','purple',720,228,'Sync'),
])

SVG_OBSERVABILITY = _diagram('EKS failure logs feed CloudWatch alarms, SNS and Slack or email alerts', [
    (100,110,'cluster','EKS cluster','Failed pod','gold'),
    (335,110,'pulse','CloudWatch','Insights','blue'),
    (565,110,'route','Amazon SNS','Notification','purple'),
    (800,110,'mail','Alert','Slack / email','teal'),
], [
    ('M172 110H263','blue',218,98,'Logs'),
    ('M407 110H493','purple',450,98,'Alarm'),
    ('M637 110H728','teal',682,98,'Notify'),
],220)

SVG_CANARY = _diagram('Argo Rollouts controls ingress weights. Stable receives 90 percent and canary receives 10 percent.', [
    (105,160,'user','Users','Requests','blue'),
    (410,160,'route','Ingress','Argo Rollouts','purple'),
    (775,80,'cluster','Stable · v1','90% traffic','blue'),
    (775,240,'cluster','Canary · v2','10% traffic','teal'),
], [
    ('M177 160H338','blue',258,148,'Traffic'),
    ('M482 145H525Q540 145 540 130V95Q540 80 555 80H703','blue',625,68,'90%'),
    ('M482 175H525Q540 175 540 190V225Q540 240 555 240H703','teal',625,228,'10%'),
])

DEVOPS_PROJECTS = {
    "gitops_eks": {
        "title": "GitOps Deployment on EKS with Argo CD",
        "tags": ["Kubernetes", "Argo CD", "EKS", "GitHub Actions"],
        "desc": "Implement a full GitOps workflow where infrastructure updates are triggered by git commits.",
        "category": "devops",
        "diagram": SVG_GITOPS,
        "problem": "Manual deployments via `kubectl` are error-prone and lack audit trails.",
        "use_cases": ["Self-Healing Infrastructure", "Audit & Compliance", "Automated Rollbacks"],
        "architecture": ["GitHub (App & Config Repos)", "GitHub Actions (CI)", "Amazon ECR", "Argo CD (GitOps Controller)", "EKS Cluster"],
        "steps": [
            "Step 1: Set up EKS Cluster and install Argo CD.",
            "Step 2: Create GitHub Actions workflow to build Docker image and push to ECR.",
            "Step 3: Update K8s manifests in the Config Repo with the new image tag automatically.",
            "Step 4: Argo CD detects the change in git and syncs the cluster state."
        ]
    },
    "cicd_end_to_end": {
        "title": "End-to-End CI/CD Pipeline on AWS",
        "tags": ["CI/CD", "GitHub Actions", "ECR", "EKS"],
        "desc": "A production-grade pipeline handling code build, test, security scan, and deployment.",
        "category": "devops",
        "diagram": SVG_PIPELINE,
        "problem": "Software release cycles are slow and buggy without automated testing and deployment.",
        "use_cases": ["Rapid Prototyping", "Zero-Downtime Deployment", "Quality Assurance"],
        "architecture": ["Source Code (Git)", "Build Server (Actions)", "Test Suite (PyTest/Jest)", "Container Registry (ECR)", "Orchestrator (EKS)"],
        "steps": [
            "Step 1: Push code to main branch.",
            "Step 2: Trigger GitHub Actions: Lint -> Test -> Build.",
            "Step 3: Authenticate with AWS & push image to ECR.",
            "Step 4: Commit new version tag to the infrastructure repo.",
            "Step 5: Verify deployment rollout on EKS."
        ]
    },
    "multi_env_gitops": {
        "title": "Multi-Environment GitOps Strategy",
        "tags": ["Argo CD", "Kustomize", "Strategy"],
        "desc": "Manage Dev, Staging, and Production environments using Kustomize overlays and Argo CD Applications.",
        "category": "devops",
        "diagram": SVG_MULTI_ENV,
        "problem": "Managing configuration drift across multiple environments is a nightmare.",
        "use_cases": ["Blue/Green Deployment Preparation", "Environment Isolation", "Feature Testing"],
        "architecture": ["Kustomize Overlays (base, dev, prod)", "Argo CD ApplicationSet", "Namespaces/Clusters Isolation"],
        "steps": [
            "Step 1: Structure git repo with `base/` and `overlays/dev`, `overlays/prod`.",
            "Step 2: Configure Argo CD to track branches or folders.",
            "Step 3: Push change to Dev branch -> Auto-sync to Dev namespace.",
            "Step 4: Create PR to Prod branch -> Manual Approval -> Sync to Prod."
        ]
    },
    "irsa_security": {
        "title": "Secure Pipelines with IRSA (IAM Roles)",
        "tags": ["Security", "IAM", "EKS", "OIDC"],
        "desc": "Eliminate long-lived AWS keys in Kubernetes by using OIDC and IAM Roles for Service Accounts.",
        "category": "devops",
        "diagram": SVG_IRSA,
        "problem": "Hardcoding AWS Access Keys in K8s Secrets is a major security risk.",
        "use_cases": ["S3 Access from Pods", "Least Privilege Security", "Compliant Banking Apps"],
        "architecture": ["EKS OIDC Provider", "AWS IAM Role with Trust Policy", "K8s Service Account", "Pod Identity"],
        "steps": [
            "Step 1: Create an OIDC provider for the EKS cluster.",
            "Step 2: Create an IAM Policy (e.g. S3ReadOnly).",
            "Step 3: Create an IAM Role trusting the OIDC provider.",
            "Step 4: Annotate the K8s Service Account with the Role ARN.",
            "Step 5: Deploy Pod using that Service Account."
        ]
    },
    "blue_green_eks": {
        "title": "Blue-Green Deployment on EKS",
        "tags": ["EKS", "ALB", "Argo CD", "Strategy"],
        "desc": "Implement zero-downtime releases by running two versions (Blue & Green) and switching traffic via ALB.",
        "category": "devops",
        "diagram": SVG_BLUE_GREEN,
        "problem": "Standard rolling updates can fail mid-way, leaving the application in a mixed state.",
        "use_cases": ["Critical Banking Apps", "Instant Rollback availability"],
        "architecture": ["AWS ALB Ingress Controller", "Blue ReplicaSet (Active)", "Green ReplicaSet (Idle)", "Argo Rollouts"],
        "steps": [
            "Step 1: Install Argo Rollouts controller.",
            "Step 2: Define Rollout resource with BlueGreen strategy.",
            "Step 3: Deploy v1 (Blue).",
            "Step 4: Deploy v2 (Green). Rollouts creates a Preview service.",
            "Step 5: Promote v2. ALB switches Active Service to Green pods."
        ]
    },
    "terraform_gitops": {
        "title": "Infra Deployment: Terraform + GitOps",
        "tags": ["Terraform", "GitHub Actions", "Argo CD"],
        "desc": "A complete workflow: Terraform provisions the EKS cluster, and Argo CD immediately fills it with workloads.",
        "category": "devops",
        "diagram": SVG_TF_GITOPS,
        "problem": "Infrastructure and Application layers are frequent silos. Changes in one break the other.",
        "use_cases": ["Platform Engineering", "Bootstrap New Clusters", "Disaster Recovery"],
        "architecture": ["Terraform (EKS, VPC, IAM)", "S3 Backend (State)", "Argo CD (Bootstrap)", "GitHub Actions"],
        "steps": [
            "Step 1: Terraform creates VPC and EKS.",
            "Step 2: Terraform Helm Provider installs Argo CD.",
            "Step 3: Terraform configures Argo CD to watch the App Repo.",
            "Step 4: Cluster boots up pre-loaded with applications."
        ]
    },
    "monorepo_cicd": {
        "title": "Monorepo CI/CD with Argo CD",
        "tags": ["Monorepo", "Microservices", "Argo CD"],
        "desc": "Manage multiple microservices in a single repo with selective build triggers and independent deployments.",
        "category": "devops",
        "diagram": SVG_MONOREPO,
        "problem": "Rebuilding all 50 services when only 1 changes is inefficient and slow.",
        "use_cases": ["Microservices Backend", "Unified Frontend/Backend Repo"],
        "architecture": ["GitHub Actions 'paths' filter", "Argo CD Multi-Source", "Helm umbrella charts"],
        "steps": [
            "Step 1: Organize Monorepo (`services/cart`, `services/user`).",
            "Step 2: Configure CI path filters to only build changed folders.",
            "Step 3: Create separate Argo CD Applications for each service.",
            "Step 4: Verify that changing 'User' service only redeploys 'User'."
        ]
    },
    "dr_gitops": {
        "title": "Disaster Recovery GitOps (Multi-Region)",
        "tags": ["DR", "Route53", "Multi-Region"],
        "desc": "Achieve high availability by replicating state to a DR region using GitOps for rapid recovery.",
        "category": "devops",
        "diagram": SVG_DR_GITOPS,
        "problem": "If `us-east-1` goes down, the entire business halts.",
        "use_cases": ["Business Continuity", "Global Latency Reduction"],
        "architecture": ["Primary Cluster (US)", "DR Cluster (EU)", "Route53 DNS Failover", "Git Config Source of Truth"],
        "steps": [
            "Step 1: Spin up standby cluster in secondary region.",
            "Step 2: Point Argo CD in DR cluster to the SAME git repo.",
            "Step 3: Configure Route53 Health Checks.",
            "Step 4: Simulate outage; Route53 shifts traffic to DR."
        ]
    },
    "observability_gitops": {
        "title": "GitOps Pipeline with Observability",
        "tags": ["CloudWatch", "Observability", "SNS"],
        "desc": "Integrate monitoring into the deployment pipeline to auto-alert on failed deployments.",
        "category": "devops",
        "diagram": SVG_OBSERVABILITY,
        "problem": "Silent failures in automated pipelines lead to outages.",
        "use_cases": ["Proactive Incident Response", "SLA Monitoring"],
        "architecture": ["Amazon CloudWatch Container Insights", "Argo CD Notifications", "AWS SNS", "Slack Webhook"],
        "steps": [
            "Step 1: Enable Container Insights on EKS.",
            "Step 2: Configure CloudWatch Alarms (CPU/Error Rate).",
            "Step 3: Connect Argo CD to SNS/Slack for sync status.",
            "Step 4: Receive alert upon deployment failure."
        ]
    },
    "zero_downtime_canary": {
        "title": "Zero-Downtime Canary Deployment",
        "tags": ["Argo Rollouts", "Canary", "Strategy"],
        "desc": "Progressive delivery: Release new version to 10% of users, analyze metrics, then roll out fully.",
        "category": "devops",
        "diagram": SVG_CANARY,
        "problem": "Big Bang deployments risk affecting 100% of users with a bug.",
        "use_cases": ["A/B Testing", "Risk Mitigation"],
        "architecture": ["Argo Rollouts", "Ingress Controller (ALB/Nginx)", "AnalysisTemplate (Metrics)"],
        "steps": [
            "Step 1: Define Rollout with `setWeight: 10`.",
            "Step 2: Deploy new image tag.",
            "Step 3: Argo routes 10% traffic to canary.",
            "Step 4: Wait/Analyze. If success, increase to 100%. If fail, auto-rollback."
        ]
    }
}

def render():
    devops_img = url_for('image_file', filename='devops.png')
    projects_json = json.dumps(DEVOPS_PROJECTS)
    
    html = f"""
    <style>
        /* Copied styling for consistency with Cloud Projects */
        .card {{ background: transparent !important; box-shadow: none !important; border: none !important; padding: 0 !important; }}
        .container {{ max-width: 100% !important; padding: 0 !important; margin: 0 !important; width: 100% !important; }}

        .project-grid {{
            display: grid; grid-template-columns: repeat(auto-fill, minmax(350px, 1fr));
            gap: 40px; padding: 60px 40px; max-width: 1600px; margin: 0 auto; align-items: stretch;
        }}
        .project-card {{
            background: rgba(255, 255, 255, 0.85); backdrop-filter: blur(20px); -webkit-backdrop-filter: blur(20px);
            border-radius: 20px; padding: 35px; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.05), inset 0 0 0 1px rgba(255,255,255,0.6);
            transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275); position: relative; overflow: hidden;
            display: flex; flex-direction: column; justify-content: space-between; min-height: 400px; cursor: pointer; z-index: 1;
        }}
        .project-card:hover {{ transform: translateY(-8px) scale(1.02); background: rgba(255,255,255,0.95); z-index: 10; box-shadow: 0 20px 25px -5px rgba(0,0,0,0.1); }}
        .project-card::before {{ content: ''; position: absolute; top:0; left:0; width: 100%; height: 6px; background: linear-gradient(90deg, #3b82f6, #8b5cf6); }}
        
        .card-header {{ display: flex; justify-content: space-between; margin-bottom: 25px; }}
        .project-title {{ font-size: 1.5rem; font-weight: 800; color: #0f172a; margin: 0; padding-right: 15px; }}
        
        .project-icon {{ width: 52px; height: 52px; object-fit: contain; filter: drop-shadow(0 2px 4px rgba(0,0,0,0.1)); }}
        
        .project-tags {{ display: flex; gap: 10px; flex-wrap: wrap; margin-bottom: 25px; }}
        .tag {{ background: #eff6ff; color: #1e40af; padding: 8px 16px; border-radius: 12px; font-size: 0.75rem; font-weight: 700; border: 1px solid #dbeafe; }}
        .project-desc {{ color: #475569; font-size: 1.05rem; line-height: 1.6; margin-bottom: 30px; flex-grow: 1; font-weight: 500; }}
        
        .view-btn {{ align-self: flex-start; padding: 12px 24px; background: linear-gradient(135deg, #3b82f6 0%, #2563eb 100%); color: white; border-radius: 99px; font-weight: 800; display: flex; gap: 10px; transition: all 0.3s ease; }}
        .view-btn::after {{ content: '→'; font-size: 1.25em; line-height: 1; }}

        .back-link {{ display: inline-flex; margin: 50px; color: #0f172a; font-weight: 800; text-decoration: none; background: white; padding: 16px 32px; border-radius: 9999px; box-shadow: 0 10px 15px -3px rgba(0,0,0,0.1); transition: all 0.3s; text-transform: uppercase; }}
        .back-link:hover {{ transform: translateY(-3px); color: #2563eb; }}

        /* Modal */
        .modal-overlay {{ position: fixed; top: 0; left: 0; width: 100%; height: 100%; background: rgba(15, 23, 42, 0.85); backdrop-filter: blur(8px); opacity: 0; visibility: hidden; transition: all 0.3s; z-index: 9999; display: flex; align-items: center; justify-content: center; padding: 20px; }}
        .modal-overlay.active {{ opacity: 1; visibility: visible; }}
        .modal-content {{ background: #fff; width: 1000px; max-width: 95vw; height: 90vh; border-radius: 24px; display: flex; flex-direction: column; overflow: hidden; transform: scale(0.95); transition: all 0.3s; }}
        .modal-overlay.active .modal-content {{ transform: scale(1); }}
        .modal-header {{ background: linear-gradient(135deg, #3b82f6 0%, #1d4ed8 100%); padding: 30px 40px; color: white; display: flex; justify-content: space-between; }}
        .modal-title {{ font-size: 2.25rem; font-weight: 800; }}
        .close-btn {{ background: rgba(255,255,255,0.2); border: none; color: white; width: 44px; height: 44px; border-radius: 50%; font-size: 24px; cursor: pointer; }}
        .modal-body {{ padding: 40px; overflow-y: auto; background: #f8fafc; color: #334155; }}
        
        #mDiagram {{
            background: radial-gradient(#dce6f3 .85px, transparent 1px) 0 0 / 16px 16px, #f8fbff;
            border: 1px solid #d8e3f1; border-radius: 16px; margin-bottom: 40px;
            overflow-x: auto; padding: 8px; max-width: 100%; box-sizing: border-box;
        }}
        #mDiagram .arch-svg {{ display: block; width: 100%; min-width: 790px; height: auto;
            font-family: Inter, system-ui, sans-serif; text-anchor: middle; }}
        #mDiagram:focus-visible {{ outline: 3px solid #2563eb; }}
        @media (prefers-reduced-motion: no-preference) {{
            #mDiagram .dv-signal {{ animation: dv-flow 1.8s linear infinite; }}
            @keyframes dv-flow {{ to {{ stroke-dashoffset: -60; }} }}
        }}
        @media (max-width: 940px) {{
            #mDiagram {{ margin-inline: -24px; max-width: none; }}
        }}
        
        .modal-section {{ margin-bottom: 40px; background: white; padding: 30px; border-radius: 16px; border: 1px solid #e2e8f0; }}
        .modal-section h3 {{ font-size: 1.5rem; color: #0f172a; margin-top: 0; margin-bottom: 20px; font-weight: 800; }}
        
        ul.arch-list, ul.step-list {{ list-style-type: none; padding: 0; }}
        ul.arch-list li {{ background: #f8fafc; padding: 12px 16px; border-radius: 8px; margin-bottom: 10px; border: 1px solid #e2e8f0; font-weight: 600; }}
        ul.step-list li {{ position: relative; padding-left: 20px; margin-bottom: 15px; font-size: 1.05rem; }}
    </style>


    <div class="project-grid">
    """
    
    for key, proj in DEVOPS_PROJECTS.items():
        tags_html = "".join([f'<span class="tag">{tag}</span>' for tag in proj.get("tags", [])])
        html += f"""
        <div class="project-card" onclick="openModal('{key}')">
            <div class="card-header">
                <div class="project-title">{proj['title']}</div>
                <img src="{devops_img}" alt="DevOps" class="project-icon">
            </div>
            <div class="project-tags">{tags_html}</div>
            <div class="project-desc">{proj['desc']}</div>
            <div class="view-btn">View Details</div>
        </div>
        """
        
    html += f"""
    </div>
    <div style="text-align: center; margin-bottom: 40px;">
        <a href="/projects" class="back-link">← Back to Projects</a>
    </div>

    <!-- MODAL -->
    <div class="modal-overlay" id="projectModal" onclick="closeModal(event)">
        <div class="modal-content">
            <div class="modal-header">
                <div class="modal-title" id="mTitle"></div>
                <button class="close-btn" onclick="closeModal(event)">&times;</button>
            </div>
            <div class="modal-body">
                <div class="modal-section">
                    <h3>Architecture:</h3>
                    <div class="diagram-container" id="mDiagram" role="region" tabindex="0" aria-label="Architecture diagram, scroll horizontally to explore"></div>
                </div>
                <div class="modal-section">
                    <h3>⚠️ Problem</h3>
                    <div id="mProblem" style="font-size: 1.1rem; color: #b91c1c; font-weight: 500;"></div>
                </div>
                <div class="modal-section">
                    <h3>🏗️ Architecture</h3>
                    <ul class="arch-list" id="mArch"></ul>
                </div>
                <div class="modal-section">
                    <h3>Steps:</h3>
                    <ul class="step-list" id="mSteps"></ul>
                </div>
            </div>
        </div>
    </div>

    <script>
        const projects = {projects_json};
        function openModal(key) {{
            const proj = projects[key];
            document.getElementById('mTitle').innerText = proj.title;
            document.getElementById('mDiagram').innerHTML = proj.diagram;
            document.getElementById('mDiagram').scrollLeft = 0;
            document.getElementById('mProblem').innerText = proj.problem;
            
            const archList = document.getElementById('mArch');
            archList.innerHTML = '';
            proj.architecture.forEach(item => {{
                const li = document.createElement('li');
                li.innerText = item;
                archList.appendChild(li);
            }});

            const stepList = document.getElementById('mSteps');
            stepList.innerHTML = '';
            proj.steps.forEach(step => {{
                const li = document.createElement('li');
                li.innerText = step;
                stepList.appendChild(li);
            }});

            document.getElementById('projectModal').classList.add('active');
        }}
        function closeModal(e) {{
            if (e.target.classList.contains('modal-overlay') || e.target.closest('.close-btn')) {{
                document.getElementById('projectModal').classList.remove('active');
            }}
        }}
    </script>
    """
    return html
