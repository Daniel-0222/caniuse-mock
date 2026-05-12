"""Can I Use mock site - Flask application."""
import json
import os
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")

# Load features at startup
with open(os.path.join(DATA_DIR, "seed_features.json")) as f:
    ALL_FEATURES = json.load(f)

FEATURES_BY_ID = {feat["id"]: feat for feat in ALL_FEATURES}

# Category groupings for index page
CATEGORIES = ["CSS", "HTML5", "JS", "JS API", "SVG", "Security", "Other"]

# Browser metadata
BROWSERS = {
    "chrome": {"name": "Chrome", "current": 148, "type": "desktop"},
    "edge": {"name": "Edge", "current": 147, "type": "desktop"},
    "safari": {"name": "Safari", "current": "26.4", "type": "desktop"},
    "firefox": {"name": "Firefox", "current": 150, "type": "desktop"},
    "opera": {"name": "Opera", "current": 131, "type": "desktop"},
    "ie": {"name": "IE", "current": 11, "type": "desktop"},
    "chrome_android": {"name": "Chrome for Android", "current": 147, "type": "mobile"},
    "safari_ios": {"name": "Safari on iOS", "current": "26.4", "type": "mobile"},
    "samsung": {"name": "Samsung Internet", "current": 29, "type": "mobile"},
    "opera_mini": {"name": "Opera Mini", "current": "all", "type": "mobile"},
    "opera_mobile": {"name": "Opera Mobile", "current": 80, "type": "mobile"},
}

DESKTOP_BROWSERS = ["chrome", "edge", "safari", "firefox", "opera", "ie"]
MOBILE_BROWSERS = ["chrome_android", "safari_ios", "samsung", "opera_mini", "opera_mobile"]


def get_support_class(support_str):
    """Convert support string to CSS class."""
    if not support_str:
        return "unknown"
    s = support_str.strip().split()[0]
    if s == "y":
        return "y"
    elif s == "a":
        return "a"
    elif s == "n":
        return "n"
    elif s.startswith("p"):
        return "a"
    return "n"


def search_features(query):
    """Search features by title, description, tags, and id."""
    query = query.lower().strip()
    if not query:
        return []
    results = []
    for feat in ALL_FEATURES:
        score = 0
        if query == feat["id"]:
            score = 100
        elif query in feat["title"].lower():
            score = 80
        elif any(query == tag for tag in feat.get("tags", [])):
            score = 70
        elif any(query in tag for tag in feat.get("tags", [])):
            score = 50
        elif query in feat.get("description", "").lower():
            score = 30
        if score > 0:
            results.append((score, feat))
    results.sort(key=lambda x: (-x[0], x[1]["title"]))
    return [r[1] for r in results]


def compute_browser_scores():
    """Compute browser scores (number of features supported)."""
    scores = {}
    for browser_id in DESKTOP_BROWSERS + MOBILE_BROWSERS:
        count = 0
        for feat in ALL_FEATURES:
            support_data = feat.get("support", {}).get(browser_id, [])
            if support_data:
                last = support_data[-1]
                if last["support"].startswith("y"):
                    count += 1
                elif last["support"].startswith("a"):
                    count += 0.5
        scores[browser_id] = {
            "name": BROWSERS[browser_id]["name"],
            "version": BROWSERS[browser_id]["current"],
            "score": int(count),
        }
    return scores


@app.route("/")
def home():
    """Home page or search results."""
    query = request.args.get("search", "").strip()
    if query:
        results = search_features(query)
        return render_template(
            "search_results.html",
            query=query,
            results=results,
            total=len(results),
            browsers=BROWSERS,
            desktop_browsers=DESKTOP_BROWSERS,
            mobile_browsers=MOBILE_BROWSERS,
            get_support_class=get_support_class,
        )
    latest = sorted(ALL_FEATURES, key=lambda f: f.get("date_added", ""), reverse=True)[:5]
    most_searched = [
        FEATURES_BY_ID.get(fid)
        for fid in ["webp", "flexbox", "css-grid", "css-gap", "dvh"]
        if fid in FEATURES_BY_ID
    ]
    scores = compute_browser_scores()
    return render_template(
        "home.html",
        latest=latest,
        most_searched=most_searched,
        scores=scores,
    )


@app.route("/<feature_id>")
def feature_detail(feature_id):
    """Feature detail page."""
    feat = FEATURES_BY_ID.get(feature_id)
    if not feat:
        # Try searching for it
        results = search_features(feature_id.replace("-", " "))
        if results:
            feat = results[0]
        else:
            return render_template("404.html", feature_id=feature_id), 404
    return render_template(
        "feature_detail.html",
        feature=feat,
        browsers=BROWSERS,
        desktop_browsers=DESKTOP_BROWSERS,
        mobile_browsers=MOBILE_BROWSERS,
        get_support_class=get_support_class,
    )


@app.route("/ciu/index")
def feature_index():
    """Index of all features by category."""
    by_category = {}
    for cat in CATEGORIES:
        by_category[cat] = sorted(
            [f for f in ALL_FEATURES if cat in f.get("categories", [])],
            key=lambda f: f["title"].lower(),
        )
    return render_template("index.html", categories=CATEGORIES, by_category=by_category)


@app.route("/ciu/comparison")
def compare_browsers():
    """Browser comparison page."""
    return render_template(
        "compare.html",
        browsers=BROWSERS,
        desktop_browsers=DESKTOP_BROWSERS,
        mobile_browsers=MOBILE_BROWSERS,
        categories=CATEGORIES,
        features=ALL_FEATURES,
        get_support_class=get_support_class,
    )


@app.route("/ciu/about")
def about():
    """About page."""
    return render_template("about.html")


@app.route("/ciu/news")
def news():
    """News page."""
    latest = sorted(ALL_FEATURES, key=lambda f: f.get("date_added", ""), reverse=True)[:10]
    return render_template("news.html", latest=latest)


# --- API routes for search ---

@app.route("/api/search")
def api_search():
    """JSON search API."""
    query = request.args.get("q", "").strip()
    results = search_features(query)
    return jsonify([
        {
            "id": f["id"],
            "title": f["title"],
            "usage_global": f["usage_global"],
            "baseline": f.get("baseline"),
        }
        for f in results[:20]
    ])


@app.route("/api/feature/<feature_id>")
def api_feature(feature_id):
    """JSON feature detail API."""
    feat = FEATURES_BY_ID.get(feature_id)
    if not feat:
        return jsonify({"error": "not found"}), 404
    return jsonify(feat)


# --- Env support routes (hidden) ---

@app.route("/env/reset", methods=["POST"])
def env_reset():
    """Reset environment state."""
    return jsonify({"status": "ok", "message": "State reset"})


@app.route("/env/state")
def env_state():
    """Get current environment state."""
    return jsonify({
        "total_features": len(ALL_FEATURES),
        "categories": CATEGORIES,
        "browsers": list(BROWSERS.keys()),
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
