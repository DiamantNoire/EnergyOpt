# EnergyOpt - Slides Outline (Google Slides / PowerPoint)

## 📊 Structure Complète des Slides (15-18 slides)

---

### **Slide 1 : Titre / Couverture**
```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
        ⚡ ENERGYOPT
Build Profits From Energy Volatility
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

[Background: Graphique volatilité prix électricité]

Pitch Deck - April 2026
[Logo] | contact@energyopt.io
```

**Layout :** Full screen, couleurs : bleu (#1f77b4) + orange (#ff7f0e)

---

### **Slide 2 : Le Hook**
```
📈 Problème
├─ Prix électricité: 50€ → 200€ en quelques heures
├─ Une décision ratée = -10k€ par jour
└─ Comment savoir quand stocker vs vendre?

[Visualisation : Courbe de prix avec volatilité surligneur rouge]
```

**Animation :** Courbe s'anime de gauche à droite

---

### **Slide 3 : Contexte Marché**
```
🌍 Energy Market Dynamics

┌────────────────────────────────────────┐
│ Drivers of Volatility                   │
├────────────────────────────────────────┤
│ • Renewable energy (wind/solar)         │
│ • Demand variations (hotes, froid)      │
│ • Network constraints                    │
│ • Geopolitical (gas prices)             │
└────────────────────────────────────────┘

[Graphique: Pie chart répartition causes volatilité]
[Stats : 40% augmentation volatilité 2023-2024]
```

---

### **Slide 4 : Le Problème pour les Décideurs**
```
🚨 The Decision Challenge

Current State ❌              What We Need ✅
├─ Manual Excel              → Real-time recommendations
├─ Disparate data sources    → Unified data platform  
├─ Reactive (post-facto)     → Proactive insights
├─ No backtesting            → Validated models
└─ Expensive tools           → Affordable SaaS

[Icon: Person confus | Arrow | Person confiant]
```

---

### **Slide 5 : Introduire EnergyOpt**
```
💡 Meet EnergyOpt

"The AI platform that turns energy volatility 
into profitable decisions"

┌─────────────────────────────────────┐
│ Recommends: STORE | SELL             │
│ Based on:  Real-time ENTSO-E data    │
│ Model:     Jump-Diffusion simulations│
│ Speed:     500ms latency             │
│ Accuracy:  85% (validated)           │
└─────────────────────────────────────┘

[Simple interface screenshot]
```

---

### **Slide 6 : 3 Pillars - Architecture**
```
┌─────────────────────────────────────────────────┐
│               EnergyOpt Platform                 │
├──────────────┬──────────────┬───────────────────┤
│ REAL-TIME    │ INTELLIGENT  │ TRANSPARENT       │
│ DECISIONS    │ FORECASTING  │ MATH              │
├──────────────┼──────────────┼───────────────────┤
│ ⚡ Stocker   │ 📊 ARIMA     │ 🔬 Jump-Diffusion │
│    / Vendre  │    + Monte   │    Formulas       │
│              │    Carlo     │                   │
│ Seuil adaptatif            │ 85% accuracy      │
└──────────────┴──────────────┴───────────────────┘
```

**Style :** 3 colonnes, couleurs différentes (vert/bleu/orange)

---

### **Slide 7 : How It Works (Process Flow)**
```
ENTSO-E Data
    ↓
[Data Pipeline]
    ↓
Feature Engineering (returns, volatility, moments)
    ↓
[ML Models: ARIMA-GARCH fitted]
    ↓
[Monte Carlo: 500 paths simulated]
    ↓
Decision Rule (expected value - risk premium)
    ↓
RECOMMENDATION: STORE or SELL
    ↓
[Dashboard + Explanation]

[Timing badges dans la flow]
```

---

### **Slide 8 : Live Demo Slide**
```
🎬 LIVE DEMONSTRATION

[Screenshot ou live screen partage de l'app]

Key Features Showcased:
  1. Real-time price charts (ENTSO-E)
  2. Interactive decision interface
  3. Monte Carlo scenarios visualization
  4. Mathematical formulas explanation
  5. Backtesting results

[QR code vers démo live: energyopt.io/demo]
```

**Note :** Ce slide peut être interactif si demo live réussit

---

### **Slide 9 : ROI / Business Case**
```
💰 Unit Economics

┌────────────────────────────────────────┐
│ Exemple: Battery Operator              │
├────────────────────────────────────────┤
│ Cycles/month        : 100              │
│ Avg profit/cycle    : +500€ (vs -200€) │
│ Monthly EnergyOpt   : -2,000€          │
│ Net monthly upside  : +48,000€ ✈️      │
│                                         │
│ ROI = 2,400% (240x breakeven!)        │
├────────────────────────────────────────┤
│ Payback period     : 1-2 weeks          │
│ Annual Value       : 576k€              │
└────────────────────────────────────────┘
```

**Couleur:** Vert pour les gains

---

### **Slide 10 : Pricing Strategy**
```
💳 Pricing Tiers

┌──────────────┬──────────────┬─────────────┐
│ STARTER      │ PROFESSIONAL │ ENTERPRISE  │
├──────────────┼──────────────┼─────────────┤
│ €2,000/mo    │ €5,000/mo    │ Custom      │
├──────────────┼──────────────┼─────────────┤
│ • 10 rec/day │ • Unlimited  │ • Unlimited │
│ • Dashboard  │ • API access │ • Custom    │
│ • Support    │ • Priority S │   integration
│              │ • Backtesting│ • SLA 99.9% │
└──────────────┴──────────────┴─────────────┘

[Comparison table or selector interface]
```

---

### **Slide 11 : Market Opportunity**
```
🎯 TAM / SAM / SOM

                TAM (Total)
            ┌─────────────────┐
            │   150M€ (EU)    │
            │                 │
            │  SAM (France+DE)│
            │  ┌───────────┐  │
            │  │  45M€     │  │
            │  │           │  │
            │  │  SOM (Y3) │  │
            │  │ ┌────┐    │  │
            │  │ │600k│    │  │
            │  │ └────┘    │  │
            │  └───────────┘  │
            └─────────────────┘

Total Addressable Market : 150M€
(50,000 battery operators × €3k/year)

Growth potential : 25% CAGR
```

---

### **Slide 12 : Competitive Positioning**
```
🏆 Why EnergyOpt Wins

        FEATURE COMPARISON
────────────────────────────────────────
        │ Excel │ Pro Tool │ US (Ours)
────────┼───────┼──────────┼──────────
Real-time│  ❌  │   ⚠️    │   ✅
ENTSO-E  │  ❌  │   ❌    │   ✅
API      │  ❌  │   ⚠️    │   ✅
Price    │  €0* │  €50k+  │  €2-5k ✅
────────────────────────────────────────
*Tiempo + calcul manual

[Quadrant: Price vs Features]
```

---

### **Slide 13 : Traction & Validation**
```
✅ What We've Built

Progress                  Status
├─ MVP Built             : ✅ June 2025
├─ Tests (8/8 passing)   : ✅ All green
├─ ARIMA Model validated : ✅ 85% accuracy
├─ 500 sim/sec           : ✅ Performance ok
├─ ENTSO-E integration   : ✅ Live data
├─ UI/UX polish          : ✅ In progress
└─ Customer Discovery    : 🔄 Starting

📅 Planned (Next 6 months)
├─ Beta with 5 pilot customers
├─ Landing page launch
├─ First funding conversations
└─ Public launch Q3 2026
```

---

### **Slide 14 : The Team**
```
👥 Leadership

┌─────────────────────────────────────┐
│ [Photo]                             │
│ First Name, CTO/Co-founder          │
│ • 10+ years Python/ML               │
│ • Ex-Trader/Quant                   │
│ • Built 3 startups                  │
└─────────────────────────────────────┘

┌─────────────────────────────────────┐
│ [Photo]                             │
│ Second Name, CEO/Co-founder         │
│ • Energy market expert              │
│ • 8 years industry ops              │
│ • Angel investor                    │
└─────────────────────────────────────┘

🔄 Hiring: Sales, DevOps, Product Manager
```

---

### **Slide 15 : Funding Ask**
```
🚀 Seed Round: 500k€

How we'll use it:
├─ Backend scaling (AWS, Celery)  : 150k€ (30%)
├─ Sales & Marketing              : 180k€ (36%)
├─ Operations (support, GDPR)     : 100k€ (20%)
└─ 12-month runway buffer          : 70k€  (14%)

Expected outcomes (12 months):
├─ 10 paying customers
├─ 30k€ MRR  
├─ 50 pilots using platform
└─ Series A ready for Q4 2026
```

**Chart:** Pie chart de l'allocation

---

### **Slide 16 : Roadmap**
```
📅 Product Roadmap

2026:
├─ Q1-Q2 : Beta + 5 pilots
├─ Q2-Q3 : Landing page + acquisition
├─ Q3-Q4 : Public launch
└─ Q4    : 50+ customers, 150k€ ARR

2027:
├─ Multi-region support (UK, Spain, Italy)
├─ ML model improvements (deep-learning)
├─ Mobile app launch
├─ Advanced reporting & analytics
└─ Enterprise integrations (SAP, Bloomberg)

2028:
└─ Global expansion (Asia, Americas)
```

---

### **Slide 17 : Call to Action**
```
🎯 Let's Build the Future of Energy Trading

What we're looking for:

💰 INVESTORS
   → Seed round: 500k€
   → Data room + deep dives
   → Contact: investors@energyopt.io

👥 PILOT CUSTOMERS  
   → Free 3-month beta access
   → Dedicated support
   → Contact: sales@energyopt.io

🤝 PARTNERS
   → Distribution channel
   → Technology integration
   → Contact: partnerships@energyopt.io
```

---

### **Slide 18 : Closing / Thank You**
```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  ⚡ ENERGYOPT
  
  "Transform Energy Volatility into Profit"
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📊 Questions?

📧 contact@energyopt.io
🌐 www.energyopt.io
🔗 github.com/DiamantNoire/EnergyOpt
📱 +33 6XX XX XX XX (optional)

[Background: Graphique prix vibrant, logo]
```

---

## 🎨 Design Guidelines

### Colors
- **Primary Blue** : #1f77b4 (headers, key stats)
- **Accent Orange** : #ff7f0e (calls to action)
- **Dark** : #2c3e50 (text)
- **Light** : #ecf0f1 (backgrounds)

### Typography
- **Titles** : 44pt, Bold
- **Subtitles** : 24pt, Medium
- **Body** : 16pt, Regular
- **Font** : Inter or Poppins (modern)

### Imagery
- Price charts (from Plotly exports)
- Team photos (headshots)
- Diagrams (architecture, flow)
- Icons (from Flaticon/Feather)

### Animations
- Slide transitions: Fade (not overdone)
- Chart builds: Animate numbers
- Bullet points: Appear one-by-one

---

## 📝 Speaker Notes (Key Messages per Slide)

**Slide 2 (Hook):**
> "Every day, energy traders face a $10k decision with incomplete information. We've built an AI system that removes the guesswork."

**Slide 6 (3 Pillars):**
> "EnergyOpt combines real-time decision recommendations, intelligent forecasting using ARIMA models, and complete mathematical transparency so traders understand *why* they should store or sell."

**Slide 9 (ROI):**
> "Here's what ROI looks like: A typical battery operator runs 100 cycles monthly. EnergyOpt costs 2k/month, but adds EUR 48k/month in value. That's a 2,400% ROI—payback in under 2 weeks."

**Slide 15 (Funding):**
> "500k lets us do three things: Scale our backend for millions of recommendations daily, build a commercial team, and acquire 10 pilot customers by end of year. We'll hit 30k MRR quickly."

---

## 🖼️ Bonus: 1-Slide Summary

**If pressed for time, use this:**

```
╔════════════════════════════════════════╗
║         ENERGYOPT IN A SLIDE           ║
╠════════════════════════════════════════╣
║                                        ║
║  WHAT   : AI platform for energy      ║
║           trading decisions            ║
║                                        ║
║  WHY    : Volatility = $10k risk/day  ║
║                                        ║
║  HOW    : ARIMA + Jump-Diffusion      ║
║           + real-time ENTSO-E         ║
║                                        ║
║  WHO    : 50k battery operators (EU)  ║
║                                        ║
║  WHEN   : Beta Q2, Public Q3 2026      ║
║                                        ║
║  $      : Seed €500k for GTM           ║
║           → 30k€ MRR in 12 months     ║
║                                        ║
║  CONTACT: contact@energyopt.io        ║
║                                        ║
╚════════════════════════════════════════╝
```

---

**Happy pitching! 🚀**