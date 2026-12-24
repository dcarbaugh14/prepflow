import random
import streamlit as st
from PIL import Image, ImageDraw

icon = Image.new("RGB", (64, 64), "#661114")
ImageDraw.Draw(icon).ellipse((16, 16, 48, 48), fill="#FADFE1")
st.set_page_config(page_title="PrepFlow | Five-day dinner planner", page_icon=icon, layout="wide")

# Spacing uses an 8-point scale (4 for tight gaps). One radius: 8px.
st.markdown("""<style>
@import url('https://fonts.googleapis.com/css2?family=Anton&family=Source+Sans+3:wght@400;600&display=swap');
html,body,.stApp,.stApp p,.stApp li,.stApp label,.stApp button{font-family:'Source Sans 3',sans-serif}
.stApp h1,.stApp h2,.stApp h3{font-family:'Anton',sans-serif;font-weight:400;letter-spacing:.02em;text-transform:uppercase;text-align:center;color:#FADFE1;padding:0 0 8px}
.stApp h1{font-size:72px;line-height:80px}.stApp h2{font-size:36px;line-height:32px;margin-top:32px}.stApp h3{font-size:20px;line-height:28px}
.block-container{max-width:1120px;padding:64px 24px}
.stApp button,div[data-testid="stVerticalBlockBorderWrapper"],div[data-baseweb="select"]>div,div[data-testid="stAlertContainer"]{border-radius:8px}
.tag{display:inline-block;padding:4px 8px;border-radius:8px;font-size:14px;line-height:16px;margin:0 8px 8px 0;background:#4F0D10;color:#FADFE1}
.bad{background:#F2B544;color:#2B0608;font-weight:600}.ok{background:#FADFE1;color:#661114}.off{background:transparent;border:1px solid #FADFE1}
.bar{display:flex;gap:4px;height:32px;margin:8px 0 16px}
.bar div{background:#FADFE1;border-radius:8px;color:#661114;font-size:14px;display:flex;align-items:center;justify-content:center;overflow:hidden;white-space:nowrap}
footer{visibility:hidden}
.stApp [data-testid="stAlertContainer"],.stApp [data-baseweb="notification"]{background:#FADFE1!important;border:0}
.stApp [data-testid="stAlert"] *{color:#4F0D10!important}
.stApp button p{white-space:normal!important;overflow:visible!important;text-overflow:clip!important}
.stApp,header[data-testid="stHeader"]{background:#661114}
section[data-testid="stSidebar"]{background:#4F0D10}
.stApp,.stApp p,.stApp li,.stApp label,.stApp span,.stApp [data-testid="stMetricValue"]{color:#FFF5F5}
.stApp button,div[data-baseweb="select"]>div,div[data-baseweb="popover"] ul,.stApp pre,.stApp details{background:#4F0D10;color:#FFF5F5;border-color:#C9525A}
div[data-baseweb="popover"] li{color:#FFF5F5}
.stApp pre code,.stApp pre code span{color:#FFF5F5;background:transparent}
.stApp .tag.ok{color:#661114}.stApp .tag.bad{color:#2B0608}.stApp .bar div{color:#661114}
.center{text-align:center}
div[data-testid="stMetric"],div[data-testid="stMetric"] *{text-align:center;justify-content:center}
.stApp button[kind="primary"],.stApp button[data-testid="stBaseButton-primary"]{background:#FADFE1;color:#661114;border-color:#FADFE1}
.stApp button[kind="primary"] p,.stApp button[data-testid="stBaseButton-primary"] p{color:#661114;font-weight:600}
</style>""", unsafe_allow_html=True)

def meal(category, cost, protein, fiber, ingredients, shellfish=False, dairy=False, winter=True):
    return dict(category=category, cost=cost, protein=protein, fiber=fiber,
                ingredients=ingredients.split("; "), shellfish=shellfish, dairy=dairy, winter_pa=winter)

MEALS = {
    "Baked Cod & Roasted Root Veggies": meal("Finfish", 28, 42, 9, "Cod fillets (1.5 lb); Carrots (1 lb); Parsnips (1 lb); Olive oil (2 tbsp)"),
    "Lemon Herb Salmon & Quinoa": meal("Finfish", 34, 45, 8, "Wild salmon (1.5 lb); Quinoa (1.5 cups dry); Lemon (1); Kale (1 bunch)"),
    "Turkey & Lentil Winter Chili": meal("Poultry", 26, 48, 14, "Ground turkey (2 lb); Green lentils (1.5 cups dry); Crushed tomatoes (28 oz); Onions (2)"),
    "Chicken Thighs, Cabbage & Sweet Potato": meal("Poultry", 24, 44, 10, "Chicken thighs (2.5 lb); Green cabbage (1 head); Sweet potatoes (2 lb)"),
    "Tofu & Broccoli Stir-Fry": meal("Plant", 20, 32, 11, "Extra-firm tofu (2 blocks); Broccoli (2 heads); Jasmine rice (1.5 cups dry); GF tamari (3 tbsp)"),
    "Garlic Shrimp Scampi Pasta": meal("Shellfish", 36, 40, 5, "Shrimp (1.5 lb); Pasta (1 lb); Butter (4 tbsp); Garlic (4 cloves)", shellfish=True, dairy=True, winter=False),
    "Creamy Tuscan Chicken": meal("Poultry", 30, 46, 4, "Chicken breast (2 lb); Heavy cream (1 cup); Parmesan (0.5 cup); Spinach (5 oz)", dairy=True, winter=False),
}
DEFAULT_PLAN = list(MEALS)[:5]
MEALS.update(st.session_state.setdefault("custom", {}))
NAMES = list(MEALS)

# name, ingredient, cost, protein per serving, fiber per serving, flags
MAINS = [("Chicken", "Chicken thighs (2 lb)", 10, 38, 0, {"cat": "Poultry"}),
         ("Turkey", "Ground turkey (2 lb)", 11, 40, 0, {"cat": "Poultry"}),
         ("Cod", "Cod fillets (1.5 lb)", 15, 32, 0, {"cat": "Finfish"}),
         ("Salmon", "Wild salmon (1.5 lb)", 19, 35, 0, {"cat": "Finfish"}),
         ("Tofu", "Extra-firm tofu (2 blocks)", 6, 24, 3, {"cat": "Plant"}),
         ("Shrimp", "Shrimp (1.5 lb)", 17, 32, 0, {"cat": "Shellfish", "shellfish": True})]
VEG = [("Cabbage", "Green cabbage (1 head)", 3, 2, 4, {}),
       ("Carrot", "Carrots (1.5 lb)", 2, 2, 5, {}),
       ("Sweet Potato", "Sweet potatoes (2 lb)", 4, 3, 5, {}),
       ("Kale", "Kale (2 bunches)", 5, 4, 4, {}),
       ("Mushroom", "Mushrooms (1 lb)", 5, 3, 2, {}),
       ("Pepper", "Bell peppers (4)", 5, 1, 3, {"winter": False})]
BASES = [("Quinoa", "Quinoa (1.5 cups dry)", 5, 9, 5, {}),
         ("Lentils", "Green lentils (1.5 cups dry)", 3, 18, 11, {}),
         ("Brown Rice", "Brown rice (1.5 cups dry)", 2, 5, 3, {}),
         ("Barley", "Pearl barley (1.5 cups dry)", 2, 6, 8, {})]
SAUCES = [("Garlic-Lemon", "Garlic (4 cloves); Lemon (1); Olive oil (3 tbsp)", 3, 0, 0, {}),
          ("Maple-Mustard", "Maple syrup (2 tbsp); Dijon mustard (2 tbsp); Olive oil (2 tbsp)", 4, 0, 0, {}),
          ("Ginger-Tamari", "Fresh ginger (1 knob); GF tamari (3 tbsp); Sesame oil (1 tbsp)", 3, 1, 0, {}),
          ("Parmesan-Herb", "Parmesan (0.5 cup); Butter (3 tbsp); Dried thyme (1 tsp)", 4, 5, 0, {"dairy": True})]
DAYS = range(1, 6)
GATES = {"shellfish": "Shellfish allergy", "finfish": "Finfish on days 1–2", "dairy": "Dairy-free",
         "winter": "Winter-friendly produce", "budget": "Budget cap"}
PRODUCE = ("Carrots", "Parsnips", "Lemon", "Kale", "Onions", "Green cabbage", "Sweet potatoes", "Broccoli", "Garlic", "Spinach", "Mushrooms", "Bell peppers", "Fresh ginger")
PROTEIN = ("Cod", "Wild salmon", "Ground turkey", "Chicken", "Extra-firm tofu", "Shrimp")

ss = st.session_state
for d in DAYS:
    ss.setdefault(f"day_{d}", DEFAULT_PLAN[d - 1])
for g in GATES:
    ss.setdefault(g, True)
ss.setdefault("cap", 200)

def put(key, value):
    ss[key] = value

def break_it():
    ss.day_4 = "Garlic Shrimp Scampi Pasta"
    ss.shellfish = True

def reset():
    for d in DAYS:
        ss[f"day_{d}"] = DEFAULT_PLAN[d - 1]
    for g in GATES:
        ss[g] = True
    ss.cap = 200

def generate():
    day = ss.gen_day
    def allowed(part):
        f = part[5]
        return not ((ss.shellfish and f.get("shellfish")) or (ss.dairy and f.get("dairy"))
                    or (ss.winter and not f.get("winter", True))
                    or (ss.finfish and f.get("cat") == "Finfish" and day > 2))
    for _ in range(50):
        parts = [random.choice([x for x in group if allowed(x)]) for group in (MAINS, VEG, BASES, SAUCES)]
        main, veg, base, sauce = parts
        name = f"{sauce[0]} {main[0]} with {veg[0]} & {base[0]}"
        if name not in MEALS:
            break
    flags = {k: v for x in parts for k, v in x[5].items()}
    r = meal(flags["cat"], sum(x[2] for x in parts), sum(x[3] for x in parts), sum(x[4] for x in parts),
             "; ".join(x[1] for x in parts), flags.get("shellfish", False), flags.get("dairy", False), flags.get("winter", True))
    cook = {"Poultry": "until it reaches 165°F", "Finfish": "until it reaches 145°F and flakes",
            "Shellfish": "until pink and opaque", "Plant": "until golden"}[r["category"]]
    r["steps"] = [f"Cook the {base[0].lower()} according to the package.",
                  f"Cut up the {veg[0].lower()} and roast or sauté until tender.",
                  f"Cook the {main[0].lower()} {cook}.",
                  f"Combine the {sauce[0]} ingredients and toss everything together."]
    ss.custom[name] = r
    ss.latest = name

def day_issues(day, name):
    m, out = MEALS[name], []
    if ss.shellfish and m["shellfish"]:
        out.append(("shellfish", "Contains shellfish"))
    if ss.finfish and m["category"] == "Finfish" and day > 2:
        out.append(("finfish", "Finfish is scheduled after day 2"))
    if ss.dairy and m["dairy"]:
        out.append(("dairy", "Contains dairy"))
    if ss.winter and not m["winter_pa"]:
        out.append(("winter", "Not in the winter rotation"))
    return out

with st.sidebar:
    st.header("Guardrails")
    for g, label in GATES.items():
        st.toggle(label, key=g)
    st.slider("Weekly budget cap ($)", 100, 260, step=5, key="cap", disabled=not ss.budget)
    st.divider()
    show_macros = st.toggle("Show macro estimates", value=True)
    st.caption("Calibrated for high-protein, high-fiber diets.")

st.title("PrepFlow")
st.markdown('<p class="center">Plan five dinners for two and see which allergy, freshness, season or budget rule each one breaks.</p>', unsafe_allow_html=True)
_, a, b, _ = st.columns([1, 2, 2, 1])
a.button("Show a blocked plan", on_click=break_it, type="primary", use_container_width=True)
b.button("Reset week", on_click=reset, use_container_width=True)

plan = [ss[f"day_{d}"] for d in DAYS]
issues = {d: day_issues(d, plan[d - 1]) for d in DAYS}
total = sum(MEALS[n]["cost"] for n in plan)
over = ss.budget and total > ss.cap
failed = {g for found in issues.values() for g, _ in found} | ({"budget"} if over else set())
active = sum(ss[g] for g in GATES)

st.header("Plan check")
if failed:
    st.error(f"**Plan blocked.** {len(failed)} of {active} active checks failed.")
elif active:
    st.success(f"**Plan approved.** {active} of {len(GATES)} checks are on, and all of them passed.")
else:
    st.warning("**Not checked.** Every guardrail is off.")

chips = ""
for g, label in GATES.items():
    cls, mark = ("off", "Off") if not ss[g] else ("bad", "✕") if g in failed else ("ok", "✓")
    chips += f'<span class="tag {cls}">{mark} {label}</span>'
st.markdown(f'<div class="center">{chips}</div>', unsafe_allow_html=True)

st.header("Budget and nutrition")
k = st.columns(3)
k[0].metric("Groceries", f"${total}", (f"${total - ss.cap} over budget" if over else f"${ss.cap - total} under budget") if ss.budget else "Cap off", delta_color="off")
if show_macros:
    k[1].metric("Avg protein per serving", f"{sum(MEALS[n]['protein'] for n in plan) / 5:.0f} g")
    k[2].metric("Avg fiber per serving", f"{sum(MEALS[n]['fiber'] for n in plan) / 5:.0f} g")

scale = max(total, ss.cap) if ss.budget else total
bar = "".join(f'<div style="width:{MEALS[n]["cost"] / scale * 100}%">Day {i + 1} ${MEALS[n]["cost"]}</div>' for i, n in enumerate(plan))
st.markdown(f'<div class="bar">{bar}</div>', unsafe_allow_html=True)

if over:
    swaps = [(MEALS[plan[d - 1]]["cost"] - MEALS[n]["cost"], n not in plan, d, n)
             for d in DAYS for n in NAMES
             if MEALS[n]["cost"] < MEALS[plan[d - 1]]["cost"] and not day_issues(d, n)]
    if swaps:
        saved, _, d, n = max(swaps)
        st.button(f"Save ${saved}: change day {d} to {n}", on_click=put, args=(f"day_{d}", n))
    else:
        st.info("No allowed swap lowers the cost. Raise the cap or change a guardrail.")

st.header("Recipe generator")
with st.container(border=True):
    x, y = st.columns([1, 2])
    x.selectbox("Cooking it on day", list(DAYS), key="gen_day")
    x.button("Generate a new recipe", on_click=generate, type="primary", use_container_width=True)
    name = ss.get("latest")
    if name:
        r = MEALS[name]
        y.markdown(f"### {name}")
        y.caption(f"About ${r['cost']}, {r['protein']} g protein and {r['fiber']} g fiber per serving (rough estimates)")
        y.markdown("\n".join(f"- {i}" for i in r["ingredients"]))
        y.markdown("\n".join(f"{n}. {t}" for n, t in enumerate(r["steps"], 1)))
        problems = day_issues(ss.gen_day, name)
        if problems:
            y.warning(". ".join(t for _, t in problems))
        y.button(f"Add to day {ss.gen_day}", on_click=put, args=(f"day_{ss.gen_day}", name))
    else:
        y.markdown("Pick a day and generate a dinner that follows your active guardrails.")

st.header("Your week")
for d in DAYS:
    name = plan[d - 1]
    m = MEALS[name]
    with st.container(border=True):
        left, mid, right = st.columns([1, 4, 3])
        left.markdown(f"**Day {d}**")
        mid.selectbox(f"Day {d} meal", NAMES, key=f"day_{d}", label_visibility="collapsed")
        tags = [m["category"], f"${m['cost']}"]
        if m["dairy"]:
            tags.append("Dairy")
        if show_macros:
            tags += [f"{m['protein']} g protein", f"{m['fiber']} g fiber"]
        mid.markdown("".join(f'<span class="tag">{t}</span>' for t in tags), unsafe_allow_html=True)
        if issues[d]:
            right.error(". ".join(text for _, text in issues[d]))
            options = [n for n in NAMES if not day_issues(d, n)]
            if options:
                fix = min(options, key=lambda n: (n in plan, MEALS[n]["cost"]))
                right.button(f"Swap in {fix}", key=f"fix_{d}", on_click=put, args=(f"day_{d}", fix))
        else:
            right.markdown("No issues found" if active - ss.budget else "Meal checks are off")

if not failed:
    st.header("Grocery list")
    items = [i for n in plan for i in MEALS[n]["ingredients"]]
    groups = {"Produce": [], "Protein": [], "Pantry and dairy": []}
    for item in dict.fromkeys(items):
        group = "Produce" if item.startswith(PRODUCE) else "Protein" if item.startswith(PROTEIN) else "Pantry and dairy"
        count = items.count(item)
        groups[group].append(f"- {item}" + (f" × {count}" if count > 1 else ""))
    for col, (group, lines) in zip(st.columns(3), groups.items()):
        col.markdown(f"**{group}**\n\n" + "\n".join(lines))
    with st.expander("Cronometer export, one block per recipe"):
        for d, n in enumerate(plan, 1):
            st.markdown(f"**Day {d}: {n}**")
            st.code("\n".join(MEALS[n]["ingredients"]), language="text")

st.divider()
st.caption("PrepFlow is a portfolio project. Costs and nutrition are estimates. Check ingredient labels for allergens.")
