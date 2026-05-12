import json

# Browser current versions
BROWSERS = {
    "chrome": {"name": "Chrome", "versions": list(range(4, 149)), "current": 148},
    "edge": {"name": "Edge", "versions": list(range(12, 148)), "current": 147},
    "safari": {"name": "Safari", "versions": ["3.1","3.2","4","5","5.1","6","6.1","7","7.1","8","9","9.1","10","10.1","11","11.1","12","12.1","13","13.1","14","14.1","15","15.1","15.2","15.4","15.5","15.6","16.0","16.1","16.2","16.3","16.4","16.5","16.6","17.0","17.1","17.2","17.3","17.4","17.5","17.6","18.0","18.1","18.2","18.3","18.4","26.4"], "current": "26.4"},
    "firefox": {"name": "Firefox", "versions": list(range(2, 151)), "current": 150},
    "opera": {"name": "Opera", "versions": list(range(9, 132)), "current": 131},
    "ie": {"name": "IE", "versions": [6,7,8,9,10,11], "current": 11},
    "chrome_android": {"name": "Chrome for Android", "versions": [147], "current": 147},
    "safari_ios": {"name": "Safari on iOS", "versions": ["3.2","4","5","6","6.1","7","7.1","8","8.4","9","9.3","10","10.3","11","11.3","12","12.2","13","13.3","14","14.5","15","15.4","15.5","15.6","16.0","16.1","16.2","16.3","16.4","16.5","16.6","17.0","17.1","17.2","17.3","17.4","17.5","17.6","18.0","18.1","18.2","18.3","18.4","26.4","26.5"], "current": "26.4"},
    "samsung": {"name": "Samsung Internet", "versions": list(range(4, 30)), "current": 29},
    "opera_mini": {"name": "Opera Mini", "versions": ["all"], "current": "all"},
    "opera_mobile": {"name": "Opera Mobile", "versions": [12, 12.1, 80], "current": 80},
}

def make_support(chrome_y, edge_y, safari_y, ff_y, opera_y, ie_support="n"):
    """Generate support data with given 'first supported' versions."""
    support = {}
    
    # Chrome
    if chrome_y:
        support["chrome"] = [
            {"version_range": f"4-{chrome_y-1}", "support": "n"},
            {"version_range": f"{chrome_y}-148", "support": "y"},
        ]
    else:
        support["chrome"] = [{"version_range": "4-148", "support": "n"}]
    
    # Edge
    if edge_y:
        support["edge"] = [
            {"version_range": f"12-{edge_y-1}", "support": "n"},
            {"version_range": f"{edge_y}-147", "support": "y"},
        ]
    else:
        support["edge"] = [{"version_range": "12-147", "support": "n"}]
    
    # Safari
    if safari_y:
        support["safari"] = [
            {"version_range": f"3.1-{safari_y}", "support": "n"},
            {"version_range": f"{safari_y}-26.4", "support": "y"},
        ]
    else:
        support["safari"] = [{"version_range": "3.1-26.4", "support": "n"}]
    
    # Firefox
    if ff_y:
        support["firefox"] = [
            {"version_range": f"2-{ff_y-1}", "support": "n"},
            {"version_range": f"{ff_y}-150", "support": "y"},
        ]
    else:
        support["firefox"] = [{"version_range": "2-150", "support": "n"}]
    
    # Opera
    if opera_y:
        support["opera"] = [
            {"version_range": f"9-{opera_y-1}", "support": "n"},
            {"version_range": f"{opera_y}-131", "support": "y"},
        ]
    else:
        support["opera"] = [{"version_range": "9-131", "support": "n"}]
    
    # IE
    support["ie"] = [{"version_range": "6-11", "support": ie_support}]
    
    # Mobile
    support["chrome_android"] = [{"version_range": "147", "support": "y" if chrome_y else "n"}]
    support["safari_ios"] = [{"version_range": "3.2-26.4", "support": "y" if safari_y else "n"}]
    support["samsung"] = [{"version_range": "4-29", "support": "y" if chrome_y else "n"}]
    support["opera_mini"] = [{"version_range": "all", "support": "n"}]
    support["opera_mobile"] = [{"version_range": "80", "support": "y" if opera_y else "n"}]
    
    return support

def make_support_partial(chrome_y, chrome_full, edge_y, safari_y, ff_y, opera_y):
    """Support with partial support phase."""
    support = {}
    
    support["chrome"] = [
        {"version_range": f"4-{chrome_y-1}", "support": "n"},
        {"version_range": f"{chrome_y}-{chrome_full-1}", "support": "a"},
        {"version_range": f"{chrome_full}-148", "support": "y"},
    ]
    support["edge"] = [
        {"version_range": f"12-{edge_y-1}", "support": "n"},
        {"version_range": f"{edge_y}-147", "support": "y"},
    ]
    support["safari"] = [
        {"version_range": f"3.1-{safari_y}", "support": "n"},
        {"version_range": f"{safari_y}-26.4", "support": "y"},
    ]
    support["firefox"] = [
        {"version_range": f"2-{ff_y-1}", "support": "n"},
        {"version_range": f"{ff_y}-150", "support": "y"},
    ]
    support["opera"] = [
        {"version_range": f"9-{opera_y-1}", "support": "n"},
        {"version_range": f"{opera_y}-131", "support": "y"},
    ]
    support["ie"] = [{"version_range": "6-11", "support": "n"}]
    support["chrome_android"] = [{"version_range": "147", "support": "y"}]
    support["safari_ios"] = [{"version_range": "3.2-26.4", "support": "y"}]
    support["samsung"] = [{"version_range": "4-29", "support": "y"}]
    support["opera_mini"] = [{"version_range": "all", "support": "n"}]
    support["opera_mobile"] = [{"version_range": "80", "support": "y"}]
    
    return support


features = [
    {
        "id": "flexbox",
        "title": "CSS Flexible Box Layout Module",
        "description": "Method of positioning elements in horizontal or vertical stacks. Support includes all properties prefixed with flex, as well as display: flex, display: inline-flex, align-content, align-items, align-self, justify-content and order.",
        "spec_status": "CR",
        "categories": ["CSS"],
        "tags": ["css", "layout", "flexbox"],
        "baseline": "widely",
        "usage_global": 95.95,
        "usage_global_prefix": 0.18,
        "links": [{"title": "MDN Web Docs", "url": "#"}, {"title": "CSS Tricks Guide", "url": "#"}],
        "notes": "Some older browsers require vendor-prefixed properties.",
        "support": make_support_partial(21, 29, 12, "6.1", 22, 15),
        "date_added": "2012-03-15"
    },
    {
        "id": "css-grid",
        "title": "CSS Grid Layout (level 1)",
        "description": "Method of using a grid concept to lay out content, providing a mechanism for authors to divide available space for layout into columns and rows using a set of predictable sizing behaviors.",
        "spec_status": "CR",
        "categories": ["CSS"],
        "tags": ["css", "layout", "grid"],
        "baseline": "widely",
        "usage_global": 95.47,
        "usage_global_prefix": 0.14,
        "links": [{"title": "MDN Web Docs", "url": "#"}, {"title": "Grid by Example", "url": "#"}],
        "notes": "Includes support for all grid-* properties and the fr unit.",
        "support": make_support(57, 16, "10.1", 52, 44, "a"),
        "date_added": "2014-01-01"
    },
    {
        "id": "webp",
        "title": "WebP image format",
        "description": "Image format that supports lossy and lossless compression, as well as animation and alpha transparency. Created by Google.",
        "spec_status": "Other",
        "categories": ["Other"],
        "tags": ["image", "webp", "compression"],
        "baseline": "widely",
        "usage_global": 96.82,
        "usage_global_prefix": 0,
        "links": [{"title": "Google Developers", "url": "#"}],
        "notes": "Safari added support in version 14 (macOS Big Sur).",
        "support": make_support(32, 18, "14", 65, 19),
        "date_added": "2013-06-01"
    },
    {
        "id": "fetch",
        "title": "Fetch API",
        "description": "A modern replacement for XMLHttpRequest, providing a cleaner interface for making HTTP requests with Promises.",
        "spec_status": "LS",
        "categories": ["JS API"],
        "tags": ["js", "api", "fetch", "ajax", "http"],
        "baseline": "widely",
        "usage_global": 96.51,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(42, 14, "10.1", 39, 29),
        "date_added": "2015-03-01"
    },
    {
        "id": "promises",
        "title": "Promises",
        "description": "A JavaScript mechanism for executing code after a given asynchronous operation completes, avoiding the need for deeply nested callback functions.",
        "spec_status": "Other",
        "categories": ["JS"],
        "tags": ["js", "async", "promises"],
        "baseline": "widely",
        "usage_global": 96.63,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(33, 12, "7.1", 29, 20),
        "date_added": "2014-06-01"
    },
    {
        "id": "css-variables",
        "title": "CSS Custom Properties (Variables)",
        "description": "Permits the declaration and usage of cascading variables in stylesheets using the --variable-name: value syntax and var(--variable-name) function.",
        "spec_status": "CR",
        "categories": ["CSS"],
        "tags": ["css", "variables", "custom-properties"],
        "baseline": "widely",
        "usage_global": 95.82,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(49, 15, "9.1", 31, 36),
        "date_added": "2014-09-01"
    },
    {
        "id": "webgl",
        "title": "WebGL - 3D Canvas graphics",
        "description": "Method of generating dynamic 3D graphics using JavaScript, accelerated through hardware.",
        "spec_status": "REC",
        "categories": ["Other"],
        "tags": ["canvas", "3d", "webgl", "graphics"],
        "baseline": "widely",
        "usage_global": 97.18,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}, {"title": "WebGL Fundamentals", "url": "#"}],
        "notes": "Some mobile browsers have limited WebGL support.",
        "support": make_support(33, 12, "8", 24, 20),
        "date_added": "2011-01-01"
    },
    {
        "id": "websockets",
        "title": "Web Sockets",
        "description": "Bidirectional communication technology for web apps, enabling real-time data transfer between client and server.",
        "spec_status": "REC",
        "categories": ["JS API"],
        "tags": ["js", "websockets", "realtime", "api"],
        "baseline": "widely",
        "usage_global": 97.42,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(16, 12, "7", 11, 12),
        "date_added": "2010-06-01"
    },
    {
        "id": "serviceworkers",
        "title": "Service Workers",
        "description": "Method that enables applications to take advantage of persistent background processing, including hooks to enable bootstrapping of web applications while offline.",
        "spec_status": "WD",
        "categories": ["JS API"],
        "tags": ["js", "offline", "pwa", "service-worker"],
        "baseline": "widely",
        "usage_global": 96.08,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}, {"title": "Introduction to Service Workers", "url": "#"}],
        "notes": "Not supported in IE or Opera Mini.",
        "support": make_support(40, 17, "11.1", 44, 27),
        "date_added": "2015-01-01"
    },
    {
        "id": "css-animation",
        "title": "CSS Animation",
        "description": "Complex method of animating certain properties of an element using keyframes.",
        "spec_status": "WD",
        "categories": ["CSS"],
        "tags": ["css", "animation", "keyframes"],
        "baseline": "widely",
        "usage_global": 97.59,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(43, 12, "9", 16, 30),
        "date_added": "2011-03-01"
    },
    {
        "id": "border-radius",
        "title": "CSS3 Border-radius (rounded corners)",
        "description": "Method of making the border corners round. Can also be used to create circles.",
        "spec_status": "CR",
        "categories": ["CSS"],
        "tags": ["css", "border", "radius", "rounded"],
        "baseline": "widely",
        "usage_global": 98.12,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(4, 12, "5", 4, 10, "y"),
        "date_added": "2008-01-01"
    },
    {
        "id": "transforms2d",
        "title": "CSS3 2D Transforms",
        "description": "Method of transforming an element including rotating, scaling, etc. using the transform property.",
        "spec_status": "CR",
        "categories": ["CSS"],
        "tags": ["css", "transforms", "rotate", "scale"],
        "baseline": "widely",
        "usage_global": 97.95,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(36, 12, "9", 16, 23, "y"),
        "date_added": "2009-06-01"
    },
    {
        "id": "webrtc",
        "title": "WebRTC Peer-to-peer connections",
        "description": "Method of allowing two users to communicate directly, browser to browser using the RTCPeerConnection API.",
        "spec_status": "CR",
        "categories": ["JS API"],
        "tags": ["js", "webrtc", "peer", "video", "audio"],
        "baseline": "widely",
        "usage_global": 96.28,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "Not supported in IE.",
        "support": make_support(56, 79, "11", 44, 43),
        "date_added": "2013-09-01"
    },
    {
        "id": "es6-module",
        "title": "JavaScript modules via script tag",
        "description": "Loading JavaScript module scripts using <script type=\"module\">. Module scripts support import/export syntax and are deferred by default.",
        "spec_status": "LS",
        "categories": ["JS"],
        "tags": ["js", "modules", "import", "export"],
        "baseline": "widely",
        "usage_global": 95.61,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(61, 16, "11", 60, 48),
        "date_added": "2017-01-01"
    },
    {
        "id": "async-functions",
        "title": "Async functions",
        "description": "Allow the use of the await keyword with Promises, simplifying asynchronous code to look synchronous.",
        "spec_status": "Other",
        "categories": ["JS"],
        "tags": ["js", "async", "await", "promises"],
        "baseline": "widely",
        "usage_global": 95.74,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(55, 15, "10.1", 52, 42),
        "date_added": "2016-06-01"
    },
    {
        "id": "shadowdomv1",
        "title": "Shadow DOM (V1)",
        "description": "Method of establishing and maintaining functional boundaries between DOM trees and how these trees interact with each other.",
        "spec_status": "WD",
        "categories": ["HTML5"],
        "tags": ["html", "shadow-dom", "web-components"],
        "baseline": "widely",
        "usage_global": 95.88,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(53, 79, "10", 63, 40),
        "date_added": "2016-01-01"
    },
    {
        "id": "custom-elementsv1",
        "title": "Custom Elements (V1)",
        "description": "Method of defining and using new types of DOM elements within a document.",
        "spec_status": "WD",
        "categories": ["HTML5"],
        "tags": ["html", "custom-elements", "web-components"],
        "baseline": "widely",
        "usage_global": 95.88,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(54, 79, "10.1", 63, 41),
        "date_added": "2016-01-01"
    },
    {
        "id": "wasm",
        "title": "WebAssembly",
        "description": "A binary instruction format providing near-native performance for web applications, serving as a compilation target for languages like C, C++, and Rust.",
        "spec_status": "Other",
        "categories": ["Other"],
        "tags": ["wasm", "webassembly", "performance"],
        "baseline": "widely",
        "usage_global": 95.58,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}, {"title": "WebAssembly.org", "url": "#"}],
        "notes": "",
        "support": make_support(57, 16, "11", 52, 44),
        "date_added": "2017-03-01"
    },
    {
        "id": "css-filters",
        "title": "CSS Filter Effects",
        "description": "Method of applying filter effects like blur, grayscale, brightness, contrast and hue rotation to elements using the filter property.",
        "spec_status": "WD",
        "categories": ["CSS"],
        "tags": ["css", "filter", "blur", "grayscale"],
        "baseline": "widely",
        "usage_global": 96.72,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(53, 12, "9.1", 35, 40),
        "date_added": "2012-06-01"
    },
    {
        "id": "css-gradients",
        "title": "CSS Gradients",
        "description": "Method of defining a linear or radial color gradient as a CSS image using linear-gradient() and radial-gradient().",
        "spec_status": "CR",
        "categories": ["CSS"],
        "tags": ["css", "gradient", "linear", "radial", "background"],
        "baseline": "widely",
        "usage_global": 97.85,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(26, 12, "6.1", 16, 12),
        "date_added": "2010-01-01"
    },
    {
        "id": "calc",
        "title": "calc() as CSS unit value",
        "description": "Method of allowing calculated values for length units, e.g. width: calc(100% - 3em).",
        "spec_status": "CR",
        "categories": ["CSS"],
        "tags": ["css", "calc", "math", "unit"],
        "baseline": "widely",
        "usage_global": 97.68,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(26, 12, "7", 16, 15, "a"),
        "date_added": "2012-01-01"
    },
    {
        "id": "viewport-units",
        "title": "Viewport units: vw, vh, vmin, vmax",
        "description": "Length units representing a percentage of the current viewport dimensions: width (vw), height (vh), smaller of the two (vmin), or larger of the two (vmax).",
        "spec_status": "CR",
        "categories": ["CSS"],
        "tags": ["css", "viewport", "units", "vw", "vh"],
        "baseline": "widely",
        "usage_global": 97.34,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(26, 12, "8", 19, 15, "a"),
        "date_added": "2012-06-01"
    },
    {
        "id": "object-fit",
        "title": "CSS3 object-fit/object-position",
        "description": "Method of specifying how an object (image or video) should fit inside its box, similar to background-size for background images.",
        "spec_status": "CR",
        "categories": ["CSS"],
        "tags": ["css", "object-fit", "image", "video"],
        "baseline": "widely",
        "usage_global": 96.42,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(32, 16, "10", 36, 19),
        "date_added": "2014-03-01"
    },
    {
        "id": "css-sticky",
        "title": "CSS position:sticky",
        "description": "Keeps elements positioned as fixed or relative depending on how it appears in the viewport. If the element is within the viewport it behaves like position:relative, otherwise it behaves like position:fixed.",
        "spec_status": "WD",
        "categories": ["CSS"],
        "tags": ["css", "sticky", "position", "scroll"],
        "baseline": "widely",
        "usage_global": 95.82,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(56, 16, "13", 59, 43),
        "date_added": "2013-06-01"
    },
    {
        "id": "dialog",
        "title": "Dialog element",
        "description": "Method of easily creating custom dialog/modal boxes via the <dialog> element, with associated JavaScript methods.",
        "spec_status": "LS",
        "categories": ["HTML5"],
        "tags": ["html", "dialog", "modal", "popup"],
        "baseline": "newly",
        "usage_global": 94.21,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(37, 79, "15.4", 98, 24),
        "date_added": "2014-09-01"
    },
    {
        "id": "container-queries",
        "title": "CSS Container Queries (Size)",
        "description": "Allows styling elements based on the size of their container using @container rules, as an alternative to media queries.",
        "spec_status": "WD",
        "categories": ["CSS"],
        "tags": ["css", "container", "queries", "responsive"],
        "baseline": "newly",
        "usage_global": 90.85,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(105, 105, "16.0", 110, 91),
        "date_added": "2022-01-01"
    },
    {
        "id": "css-nesting",
        "title": "CSS Nesting",
        "description": "Allows nesting of CSS rules inside other rules, reducing repetition and improving readability, similar to preprocessors like Sass.",
        "spec_status": "WD",
        "categories": ["CSS"],
        "tags": ["css", "nesting", "selectors"],
        "baseline": "newly",
        "usage_global": 87.62,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(120, 120, "17.2", 117, 106),
        "date_added": "2023-06-01"
    },
    {
        "id": "view-transitions",
        "title": "View Transitions API (same-document)",
        "description": "Provides a mechanism for easily creating animated transitions between different website views/states within a single document.",
        "spec_status": "WD",
        "categories": ["JS API"],
        "tags": ["js", "transitions", "animation", "spa"],
        "baseline": "newly",
        "usage_global": 78.42,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "Not yet supported in Firefox.",
        "support": make_support(111, 111, "18.0", 0, 97),
        "date_added": "2023-03-01"
    },
    {
        "id": "css-has",
        "title": ":has() CSS relational pseudo-class",
        "description": "Selects an element if any of the relative selectors passed as parameters match at least one element when anchored against this element.",
        "spec_status": "WD",
        "categories": ["CSS"],
        "tags": ["css", "has", "selector", "parent"],
        "baseline": "newly",
        "usage_global": 90.48,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(105, 105, "15.4", 121, 91),
        "date_added": "2022-03-01"
    },
    {
        "id": "css-subgrid",
        "title": "CSS Subgrid",
        "description": "Allows a grid item to inherit grid tracks from its parent grid container using the subgrid keyword.",
        "spec_status": "CR",
        "categories": ["CSS"],
        "tags": ["css", "grid", "subgrid", "layout"],
        "baseline": "newly",
        "usage_global": 87.15,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(117, 117, "16.0", 71, 103),
        "date_added": "2019-09-01"
    },
    {
        "id": "css-color-function",
        "title": "CSS color() function",
        "description": "Allows specifying colors in various color spaces like display-p3, srgb, a98-rgb, prophoto-rgb using the color() function.",
        "spec_status": "CR",
        "categories": ["CSS"],
        "tags": ["css", "color", "p3", "gamut"],
        "baseline": "newly",
        "usage_global": 88.92,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(111, 111, "15.0", 113, 97),
        "date_added": "2022-06-01"
    },
    {
        "id": "css-cascade-layers",
        "title": "CSS Cascade Layers",
        "description": "Allows authors to explicitly control the ordering of CSS rule layers using @layer, providing more structured control over the cascade.",
        "spec_status": "CR",
        "categories": ["CSS"],
        "tags": ["css", "cascade", "layers", "specificity"],
        "baseline": "newly",
        "usage_global": 92.14,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(99, 99, "15.4", 97, 85),
        "date_added": "2022-01-01"
    },
    {
        "id": "css-scroll-snap",
        "title": "CSS Scroll Snap",
        "description": "Allows snapping of scroll position to certain points/elements after scrolling is complete, providing a native scrolling experience.",
        "spec_status": "CR",
        "categories": ["CSS"],
        "tags": ["css", "scroll", "snap", "carousel"],
        "baseline": "widely",
        "usage_global": 95.12,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(69, 79, "11", 68, 56),
        "date_added": "2016-06-01"
    },
    {
        "id": "web-share",
        "title": "Web Share API",
        "description": "Allows a site to share data (text, URLs, files) to user-selected share targets using the native OS sharing mechanism.",
        "spec_status": "WD",
        "categories": ["JS API"],
        "tags": ["js", "share", "api", "mobile"],
        "baseline": "newly",
        "usage_global": 82.65,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "Desktop support is limited; best on mobile.",
        "support": make_support(89, 93, "12.1", 0, 75),
        "date_added": "2019-01-01"
    },
    {
        "id": "webgpu",
        "title": "WebGPU",
        "description": "A modern graphics API for the web that provides access to GPU hardware for rendering and computation, succeeding WebGL.",
        "spec_status": "WD",
        "categories": ["JS API"],
        "tags": ["js", "gpu", "graphics", "compute", "3d"],
        "baseline": None,
        "usage_global": 72.35,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}, {"title": "WebGPU Spec", "url": "#"}],
        "notes": "Still evolving. Safari support is behind a flag.",
        "support": make_support(113, 113, 0, 0, 99),
        "date_added": "2023-04-01"
    },
    {
        "id": "css-transition",
        "title": "CSS Transitions",
        "description": "Method of animating changes to CSS properties using transition-property, transition-duration, transition-timing-function and transition-delay.",
        "spec_status": "WD",
        "categories": ["CSS"],
        "tags": ["css", "transition", "animation"],
        "baseline": "widely",
        "usage_global": 97.82,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(26, 12, "6.1", 16, 12),
        "date_added": "2009-01-01"
    },
    {
        "id": "canvas",
        "title": "Canvas (basic support)",
        "description": "Method of generating and manipulating 2D graphics using JavaScript via the <canvas> element and Canvas API.",
        "spec_status": "REC",
        "categories": ["HTML5"],
        "tags": ["html", "canvas", "2d", "graphics"],
        "baseline": "widely",
        "usage_global": 98.25,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(4, 12, "3.1", 2, 9, "y"),
        "date_added": "2008-01-01"
    },
    {
        "id": "svg",
        "title": "SVG (basic support)",
        "description": "Method of displaying basic SVG (Scalable Vector Graphics) using the <svg> element.",
        "spec_status": "REC",
        "categories": ["SVG"],
        "tags": ["svg", "vector", "graphics"],
        "baseline": "widely",
        "usage_global": 98.01,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(4, 12, "3.2", 3, 10, "y"),
        "date_added": "2008-01-01"
    },
    {
        "id": "geolocation",
        "title": "Geolocation",
        "description": "Method of informing a website of the user's geographical location via navigator.geolocation.",
        "spec_status": "REC",
        "categories": ["JS API"],
        "tags": ["js", "geolocation", "location", "gps"],
        "baseline": "widely",
        "usage_global": 97.15,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "Requires HTTPS in modern browsers.",
        "support": make_support(5, 12, "5", 3, 10, "y"),
        "date_added": "2009-06-01"
    },
    {
        "id": "intersectionobserver",
        "title": "Intersection Observer",
        "description": "API that can be used to understand the visibility and position of DOM elements relative to a containing element or viewport.",
        "spec_status": "WD",
        "categories": ["JS API"],
        "tags": ["js", "intersection", "observer", "lazy", "scroll"],
        "baseline": "widely",
        "usage_global": 95.98,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(51, 15, "12.1", 55, 38),
        "date_added": "2016-03-01"
    },
    {
        "id": "resizeobserver",
        "title": "Resize Observer",
        "description": "Method for monitoring changes to an element's dimensions (content or border box) without polling or attaching event handlers.",
        "spec_status": "WD",
        "categories": ["JS API"],
        "tags": ["js", "resize", "observer", "responsive"],
        "baseline": "widely",
        "usage_global": 95.42,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(64, 79, "13.1", 69, 51),
        "date_added": "2018-01-01"
    },
    {
        "id": "web-animation",
        "title": "Web Animations API",
        "description": "API for creating and controlling animations via JavaScript, providing a unified model for CSS animations and transitions.",
        "spec_status": "WD",
        "categories": ["JS API"],
        "tags": ["js", "animation", "api"],
        "baseline": "widely",
        "usage_global": 95.72,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(36, 79, "13.1", 48, 23),
        "date_added": "2015-06-01"
    },
    {
        "id": "indexeddb",
        "title": "IndexedDB",
        "description": "Client-side storage API that provides a transactional database for storing significant amounts of structured data.",
        "spec_status": "REC",
        "categories": ["JS API"],
        "tags": ["js", "storage", "database", "indexeddb"],
        "baseline": "widely",
        "usage_global": 97.52,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(24, 12, "8", 16, 15, "a"),
        "date_added": "2011-06-01"
    },
    {
        "id": "css-grid-lanes",
        "title": "CSS Grid Lanes",
        "description": "Advanced grid placement features including named grid areas and line-based placement for complex grid layouts.",
        "spec_status": "CR",
        "categories": ["CSS"],
        "tags": ["css", "grid", "layout", "lanes"],
        "baseline": "widely",
        "usage_global": 95.47,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(57, 16, "10.1", 52, 44),
        "date_added": "2017-03-01"
    },
    {
        "id": "loading-lazy-attr",
        "title": "Lazy loading via attribute for images & iframes",
        "description": "A loading attribute on images and iframes gives authors control over when the browser should start loading the resource.",
        "spec_status": "LS",
        "categories": ["HTML5"],
        "tags": ["html", "lazy", "loading", "performance", "images"],
        "baseline": "widely",
        "usage_global": 93.28,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(77, 79, "15.4", 75, 64),
        "date_added": "2019-09-01"
    },
    {
        "id": "avif",
        "title": "AVIF image format",
        "description": "A modern image format based on the AV1 video codec offering significantly better compression than WebP and JPEG.",
        "spec_status": "Other",
        "categories": ["Other"],
        "tags": ["image", "avif", "compression", "codec"],
        "baseline": "newly",
        "usage_global": 89.15,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(85, 121, "16.0", 93, 71),
        "date_added": "2020-09-01"
    },
    {
        "id": "webworkers",
        "title": "Web Workers",
        "description": "Method of running scripts in the background, separate from the main execution thread, without blocking the UI.",
        "spec_status": "LS",
        "categories": ["JS API"],
        "tags": ["js", "workers", "threads", "background"],
        "baseline": "widely",
        "usage_global": 97.85,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(4, 12, "4", 3, 10, "y"),
        "date_added": "2009-01-01"
    },
    {
        "id": "history",
        "title": "Session history management",
        "description": "Method of manipulating the user's browser session history using history.pushState and history.replaceState.",
        "spec_status": "LS",
        "categories": ["HTML5"],
        "tags": ["html", "history", "pushstate", "spa", "routing"],
        "baseline": "widely",
        "usage_global": 97.92,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(5, 12, "6", 4, 11, "y"),
        "date_added": "2010-01-01"
    },
    {
        "id": "classlist",
        "title": "classList (DOMTokenList)",
        "description": "Method of accessing and manipulating element CSS classes via the classList property and its add, remove, toggle, contains methods.",
        "spec_status": "LS",
        "categories": ["HTML5"],
        "tags": ["html", "dom", "classlist", "css-classes"],
        "baseline": "widely",
        "usage_global": 97.88,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(8, 12, "5.1", 3, 11, "a"),
        "date_added": "2010-06-01"
    },
    {
        "id": "css-if",
        "title": "CSS if() function",
        "description": "A conditional function for CSS that allows choosing between values based on whether conditions are met, enabling inline conditional logic.",
        "spec_status": "WD",
        "categories": ["CSS"],
        "tags": ["css", "conditional", "if", "function"],
        "baseline": None,
        "usage_global": 0,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "Experimental feature, not yet implemented in any browser.",
        "support": make_support(0, 0, 0, 0, 0),
        "date_added": "2025-01-01"
    },
    {
        "id": "img-srcset",
        "title": "Srcset and sizes attributes",
        "description": "Method of defining a set of images to allow the browser to choose based on viewport or device conditions.",
        "spec_status": "LS",
        "categories": ["HTML5"],
        "tags": ["html", "responsive", "images", "srcset"],
        "baseline": "widely",
        "usage_global": 96.18,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(38, 12, "9", 38, 25),
        "date_added": "2014-06-01"
    },
    {
        "id": "css-backdrop-filter",
        "title": "CSS backdrop-filter",
        "description": "Method of applying filter effects (blur, brightness, etc.) to the area behind an element, creating frosted glass effects.",
        "spec_status": "WD",
        "categories": ["CSS"],
        "tags": ["css", "backdrop", "filter", "blur", "glass"],
        "baseline": "widely",
        "usage_global": 94.85,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(76, 79, "9", 103, 63),
        "date_added": "2016-01-01"
    },
    {
        "id": "pointer-events",
        "title": "Pointer Events",
        "description": "A unified event model for handling all input from mouse, touch, and pen devices using pointer events.",
        "spec_status": "REC",
        "categories": ["JS API"],
        "tags": ["js", "pointer", "touch", "mouse", "events"],
        "baseline": "widely",
        "usage_global": 96.52,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(55, 12, "13", 59, 42),
        "date_added": "2015-01-01"
    },
    {
        "id": "css-containment",
        "title": "CSS Containment",
        "description": "The contain property allows authors to indicate that an element and its subtree are independent of the rest of the page, enabling browser optimizations.",
        "spec_status": "REC",
        "categories": ["CSS"],
        "tags": ["css", "containment", "contain", "performance"],
        "baseline": "widely",
        "usage_global": 94.28,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(52, 79, "15.4", 69, 39),
        "date_added": "2016-06-01"
    },
    {
        "id": "css-logical-props",
        "title": "CSS Logical Properties",
        "description": "Use logical rather than physical direction/dimension mappings, e.g. margin-inline-start instead of margin-left.",
        "spec_status": "CR",
        "categories": ["CSS"],
        "tags": ["css", "logical", "rtl", "i18n", "direction"],
        "baseline": "widely",
        "usage_global": 94.72,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(87, 87, "15", 66, 73),
        "date_added": "2018-09-01"
    },
    {
        "id": "csp",
        "title": "Content Security Policy 1.0",
        "description": "Mitigates cross-site scripting attacks by specifying trusted sources of content via an HTTP header or meta tag.",
        "spec_status": "REC",
        "categories": ["Security"],
        "tags": ["security", "csp", "xss", "headers"],
        "baseline": "widely",
        "usage_global": 96.85,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(25, 14, "7", 23, 15),
        "date_added": "2012-01-01"
    },
    {
        "id": "subresource-integrity",
        "title": "Subresource Integrity",
        "description": "Mechanism to verify that a fetched resource has not been manipulated, using cryptographic hashes in the integrity attribute.",
        "spec_status": "REC",
        "categories": ["Security"],
        "tags": ["security", "integrity", "hash", "sri"],
        "baseline": "widely",
        "usage_global": 95.92,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(45, 17, "11.1", 43, 32),
        "date_added": "2015-06-01"
    },
    {
        "id": "font-face",
        "title": "@font-face Web fonts",
        "description": "Method of using custom fonts on a web page via the @font-face rule, supporting formats like WOFF2, WOFF, TTF, and OTF.",
        "spec_status": "CR",
        "categories": ["CSS"],
        "tags": ["css", "fonts", "typography", "woff"],
        "baseline": "widely",
        "usage_global": 98.15,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(4, 12, "3.1", 3, 10, "y"),
        "date_added": "2008-01-01"
    },
    {
        "id": "web-bluetooth",
        "title": "Web Bluetooth API",
        "description": "Allows websites to communicate with Bluetooth Low Energy devices via the navigator.bluetooth interface.",
        "spec_status": "WD",
        "categories": ["JS API"],
        "tags": ["js", "bluetooth", "ble", "hardware", "iot"],
        "baseline": None,
        "usage_global": 68.52,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "Not supported in Firefox or Safari.",
        "support": make_support(56, 79, 0, 0, 43),
        "date_added": "2016-06-01"
    },
    {
        "id": "css-aspect-ratio",
        "title": "CSS aspect-ratio property",
        "description": "Allows setting a preferred aspect ratio for an element, which will be used in the calculation of auto sizes.",
        "spec_status": "CR",
        "categories": ["CSS"],
        "tags": ["css", "aspect-ratio", "layout", "responsive"],
        "baseline": "widely",
        "usage_global": 93.45,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(88, 88, "15", 89, 74),
        "date_added": "2021-01-01"
    },
    {
        "id": "css-gap",
        "title": "gap property for Flexbox",
        "description": "The gap property for Flexbox containers, allowing spacing between flex items without margins.",
        "spec_status": "CR",
        "categories": ["CSS"],
        "tags": ["css", "gap", "flexbox", "spacing"],
        "baseline": "widely",
        "usage_global": 93.82,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(84, 84, "14.1", 63, 70),
        "date_added": "2020-06-01"
    },
    {
        "id": "dvh",
        "title": "dvh (Small, Large, and Dynamic viewport units)",
        "description": "Viewport units that account for dynamic browser UI like mobile address bars: svh/svw (small), lvh/lvw (large), dvh/dvw (dynamic).",
        "spec_status": "CR",
        "categories": ["CSS"],
        "tags": ["css", "viewport", "units", "dvh", "svh", "lvh", "mobile"],
        "baseline": "newly",
        "usage_global": 89.72,
        "usage_global_prefix": 0,
        "links": [{"title": "MDN Web Docs", "url": "#"}],
        "notes": "",
        "support": make_support(108, 108, "15.4", 101, 94),
        "date_added": "2022-09-01"
    },
]

with open("/root/Web-Envs/caniuse-mock/data/seed_features.json", "w") as f:
    json.dump(features, f, indent=2)

print(f"Generated {len(features)} features")
