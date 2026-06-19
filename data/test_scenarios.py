"""
10 Test Scenarios for Email Generation Evaluation
Each scenario has: intent, facts, tone, and a human-written reference email.
"""

TEST_SCENARIOS = [
    {
        "id": 1,
        "intent": "Follow up after a sales meeting",
        "facts": [
            "Met with client John Morris at TechCorp on Tuesday",
            "Discussed a 12-month SaaS subscription worth $24,000",
            "Client asked for a detailed pricing breakdown",
            "Follow-up call proposed for next Thursday"
        ],
        "tone": "Professional, persuasive",
        "reference_email": """Subject: Follow-Up: Pricing Breakdown & Next Steps – TechCorp Partnership

Dear John,

Thank you for the productive meeting on Tuesday. It was a pleasure discussing how our SaaS platform can support TechCorp's goals over the next year.

As requested, I am preparing a detailed pricing breakdown for the 12-month subscription, which we discussed at $24,000. You can expect this document in your inbox by end of day tomorrow.

I would love to reconnect on Thursday to walk through the details and address any questions you may have. Please let me know if that time still works for you, or if you'd prefer an alternative slot.

Looking forward to the opportunity to partner with TechCorp.

Best regards,
[Your Name]"""
    },
    {
        "id": 2,
        "intent": "Apologize for a delayed shipment",
        "facts": [
            "Order #45231 was placed on June 1st",
            "Expected delivery was June 10th",
            "Delay caused by warehouse inventory issue",
            "New estimated delivery is June 18th",
            "Offering 15% discount on next order as compensation"
        ],
        "tone": "Apologetic, empathetic",
        "reference_email": """Subject: Important Update on Your Order #45231

Dear Valued Customer,

I sincerely apologize for the delay in delivering your order (#45231), which was placed on June 1st with an expected delivery of June 10th.

An unexpected inventory issue at our warehouse has caused this setback, and I completely understand how frustrating this must be. Your revised estimated delivery date is June 18th, and our logistics team is prioritizing your shipment.

As a token of our apology, we would like to offer you a 15% discount on your next order. A discount code will be included in your shipping confirmation email.

Thank you for your patience and understanding. Please do not hesitate to reach out if you have any further concerns.

Sincerely,
[Customer Support Team]"""
    },
    {
        "id": 3,
        "intent": "Request a letter of recommendation",
        "facts": [
            "Applying for MBA program at Harvard Business School",
            "Application deadline is September 30th",
            "Previously worked under Professor Dr. Amanda Lee for 2 years",
            "Specific strengths to highlight: leadership and analytical skills"
        ],
        "tone": "Respectful, formal",
        "reference_email": """Subject: Request for Letter of Recommendation – Harvard MBA Application

Dear Dr. Lee,

I hope this message finds you well. I am writing to respectfully request a letter of recommendation in support of my application to the MBA program at Harvard Business School.

Having had the privilege of working under your guidance for two years, I believe you are uniquely positioned to speak to my leadership capabilities and analytical skills — both of which I consider central to my professional identity.

The application deadline is September 30th, so I would be grateful if you could submit the letter before that date. I am happy to provide any supporting materials, such as my resume or personal statement, to make the process as convenient as possible for you.

Thank you sincerely for considering this request. Your support would mean a great deal to me.

With warm regards,
[Your Name]"""
    },
    {
        "id": 4,
        "intent": "Invite team to a quarterly all-hands meeting",
        "facts": [
            "Meeting is on July 15th at 10 AM",
            "Location: Main conference room, Floor 3",
            "Agenda includes Q2 results, new product roadmap, and team awards",
            "Lunch will be provided",
            "RSVP required by July 10th"
        ],
        "tone": "Friendly, enthusiastic",
        "reference_email": """Subject: You're Invited! Q3 All-Hands Meeting – July 15th 🎉

Hi Team,

We're excited to invite you to our Quarterly All-Hands Meeting on July 15th at 10:00 AM in the Main Conference Room (Floor 3)!

This quarter's agenda is packed with highlights:
- Q2 Results Review
- New Product Roadmap Reveal
- Team Awards Ceremony

And yes — lunch is on us! 🍽️

Please RSVP by July 10th so we can arrange catering accordingly. We can't wait to celebrate our wins together and look ahead to an exciting Q3.

See you there!

[Your Name]"""
    },
    {
        "id": 5,
        "intent": "Negotiate a contract renewal with a vendor",
        "facts": [
            "Current contract with CloudHost Pro expires August 31st",
            "Current annual cost is $18,000",
            "Requesting a 10% price reduction",
            "Willing to commit to a 2-year renewal",
            "Competing offers have been received"
        ],
        "tone": "Firm, professional, diplomatic",
        "reference_email": """Subject: Contract Renewal Discussion – CloudHost Pro Agreement (Expiring August 31st)

Dear [Account Manager's Name],

I am reaching out regarding our current agreement with CloudHost Pro, which is set to expire on August 31st. We have greatly valued the partnership over the past year and are interested in renewing for an extended term.

As we evaluate our options — including competing proposals we have recently received — we would like to propose a 10% reduction on the current annual rate of $18,000 in exchange for a two-year commitment. This would represent a strong vote of confidence in CloudHost Pro as our long-term infrastructure partner.

I am confident we can reach a mutually beneficial arrangement. Please let me know your availability to discuss this further at your earliest convenience.

Best regards,
[Your Name]"""
    },
    {
        "id": 6,
        "intent": "Onboard a new employee",
        "facts": [
            "New hire's name is Priya Sharma",
            "Start date is July 22nd",
            "Role: Junior Software Engineer",
            "Reporting manager is David Kim",
            "First day includes orientation at 9 AM and laptop pickup from IT"
        ],
        "tone": "Warm, welcoming, informative",
        "reference_email": """Subject: Welcome to the Team, Priya! 🎉 Your First Day Details

Dear Priya,

We are absolutely thrilled to welcome you as our new Junior Software Engineer, starting July 22nd!

Here's what to expect on your first day:
- 9:00 AM: New Employee Orientation
- Afterward: Visit the IT department to pick up your laptop and equipment

You will be reporting to David Kim, who is looking forward to meeting you and helping you settle in. Please don't hesitate to reach out to him with any questions before your start date.

We're so excited to have you join the team. See you on the 22nd!

Warm regards,
[HR Team]"""
    },
    {
        "id": 7,
        "intent": "Escalate a critical bug to engineering leadership",
        "facts": [
            "Bug causes data loss in user accounts",
            "Issue reported by 47 users in the last 24 hours",
            "Bug ID: BUG-9921",
            "Affects users on version 4.2.1",
            "No workaround currently available"
        ],
        "tone": "Urgent, technical, formal",
        "reference_email": """Subject: URGENT: Critical Data Loss Bug – BUG-9921 (Immediate Action Required)

Dear Engineering Leadership,

I am escalating a critical issue (BUG-9921) that requires immediate attention.

Over the past 24 hours, 47 users on version 4.2.1 have reported data loss within their accounts. The issue is reproducible, no workaround is currently available, and the user impact is growing.

Immediate actions requested:
1. Assign a senior engineer to investigate BUG-9921 as a P0 priority
2. Assess feasibility of a hotfix or rollback to a stable version
3. Provide an initial status update within 2 hours

This issue poses a significant risk to user trust and data integrity. I am available immediately to assist with triage.

Regards,
[Your Name]"""
    },
    {
        "id": 8,
        "intent": "Thank a client for their long-term business",
        "facts": [
            "Client: Meridian Consulting",
            "Partnership has lasted 5 years",
            "Total projects completed together: 12",
            "Most recent project: Brand Identity Redesign",
            "Offering a complimentary strategy session as a thank-you"
        ],
        "tone": "Warm, grateful, genuine",
        "reference_email": """Subject: 5 Years Together – A Heartfelt Thank You, Meridian Consulting

Dear [Client Name],

As we reflect on the past five years, I wanted to take a moment to express our sincere gratitude for the trust and confidence Meridian Consulting has placed in us.

Together, we have successfully completed 12 projects — most recently the Brand Identity Redesign — and each collaboration has been a source of pride for our entire team. Partnerships like ours are truly the foundation of what we do.

As a small token of our appreciation, we would love to offer you a complimentary strategy session to explore how we can continue to support Meridian's growth in the year ahead.

Thank you again for five wonderful years. We look forward to many more.

With gratitude,
[Your Name]"""
    },
    {
        "id": 9,
        "intent": "Request approval for a budget increase",
        "facts": [
            "Project: Digital Marketing Campaign",
            "Original budget: $50,000",
            "Requested additional amount: $15,000",
            "Reason: Expansion to two new social media platforms (TikTok and Pinterest)",
            "Expected ROI increase: 30%"
        ],
        "tone": "Confident, data-driven, formal",
        "reference_email": """Subject: Budget Increase Request – Digital Marketing Campaign ($15,000 Addition)

Dear [Approver's Name],

I am writing to request approval for a $15,000 budget addition to our Digital Marketing Campaign, bringing the total from $50,000 to $65,000.

This investment would fund an expansion to two high-growth platforms — TikTok and Pinterest — where we have identified significant untapped audience segments. Based on our current performance benchmarks and platform projections, we anticipate a 30% increase in ROI from this expanded reach.

I am confident this allocation represents a strong return on investment and aligns with our Q3 growth objectives. I have attached a detailed breakdown and projection model for your review.

Please let me know if you would like to discuss this further. I am happy to schedule a call at your convenience.

Best regards,
[Your Name]"""
    },
    {
        "id": 10,
        "intent": "Decline a job offer politely",
        "facts": [
            "Job offer was for Senior Product Manager at Nexus Inc.",
            "Offered salary: $120,000",
            "Reason for declining: Accepted a position closer to home",
            "Want to maintain a positive relationship for future opportunities"
        ],
        "tone": "Polite, gracious, professional",
        "reference_email": """Subject: Re: Senior Product Manager Offer – Nexus Inc.

Dear [Hiring Manager's Name],

Thank you so much for offering me the Senior Product Manager position at Nexus Inc. After careful consideration, I must respectfully decline the offer.

I have recently accepted a role closer to home, which better aligns with my current personal priorities. This was a genuinely difficult decision — the team at Nexus impressed me greatly throughout the interview process, and the $120,000 offer was very competitive.

I hold Nexus Inc. in very high regard and sincerely hope our paths will cross again in the future. I would welcome the opportunity to stay in touch.

Thank you again for your time and consideration.

Warm regards,
[Your Name]"""
    },
]
