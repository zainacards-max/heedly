# Content migrated from the Heedly site on Shopify (8d2e0g-kt.myshopify.com), 21 Dec 2026.
# Internal links use the old Shopify paths; build.py rewrites them.

HOME_META = {
    "title": "Heedly: Shopify Product Warnings and Customer Acknowledgement",
    "description": "Add targeted product and cart warnings in Shopify with Heedly. Try the free warning generator and interactive demo. Free plan available.",
}

HOME = """
<div class="sv-region sv-hero"> <div class="sv-wrap sv-hero-grid"> <div> <div class="sv-app-name"><span class="sv-app-icon" aria-hidden="true">!</span>Heedly: Product Warnings</div> <h1>Make important product details clear before checkout.</h1> </div> <div> <p>Shopify product warnings that inform shoppers before they buy. Show the right notice, target the relevant products, and require confirmation when it matters.</p> <div class="sv-actions"><a class="sv-btn" href="APP_URL">Install on Shopify <span aria-hidden="true">↗</span></a><a class="sv-btn sv-secondary" href="#heedly-demo">Try the interactive demo</a></div> <p class="sv-hero-caption">Free plan available. Pro adds mandatory confirmation.</p> </div> </div> </div>
<div class="sv-region sv-demo-section" id="heedly-demo"> <div class="sv-wrap"> <selvan-warning-demo class="sv-demo-panels"> <div class="sv-demo-controls"> <h2>Try a warning before checkout.</h2> <p>Choose a sample notice, then try the simulated checkout with and without confirmation. This is an illustration, not a real purchase.</p> <div class="sv-field"> <label for="sv-scenario">Sample warning</label> <select id="sv-scenario" data-scenario=""> <option value="1" data-title="Care instructions" data-message="Wash before first use. Clean the lid and straw regularly. Avoid very hot drinks when using the straw.">Care instructions</option> <option value="2" data-title="Delivery information" data-message="This product has an example of a longer dispatch time. Check the estimated delivery before ordering.">Delivery information</option> <option value="3" data-title="Check compatibility" data-message="Please verify that the dimensions or specifications suit your intended use before ordering.">Product compatibility</option> </select> </div> <label class="sv-demo-switch"><input type="checkbox" data-required="" checked=""> Require acknowledgement (Pro)</label> </div> <div class="sv-demo-stage"> <div class="sv-preview"> <div class="sv-preview-top"><span>Product page preview</span><span class="sv-preview-tag">Simulation</span></div> <div class="sv-preview-body"> <div class="sv-product"> <div class="sv-product-placeholder" role="img" aria-label="Insulated tumbler"></div> <div><h3>Insulated tumbler · 1.18 L</h3><p>€22,00</p></div> </div> <div class="sv-warning"> <span class="sv-warning-symbol" aria-hidden="true">⚠</span> <div><strong data-warning-title="">Care instructions</strong><p data-warning-message="">Wash before first use. Clean the lid and straw regularly. Avoid very hot drinks when using the straw.</p> <label class="sv-confirm" data-ack=""><input type="checkbox" data-consent=""> I have read and understood the notice.</label> </div> </div> <button type="button" class="sv-btn" data-simulate="">Simulate checkout <span aria-hidden="true">→</span></button> <p class="sv-status" role="status" aria-atomic="true" data-status="" data-ready="Try continuing without confirming." data-blocked="Blocked: please acknowledge the notice before continuing." data-passed="Allowed: the simulated checkout can continue.">Try continuing without confirming.</p> </div> </div> </div> </selvan-warning-demo> </div> </div>
<div class="sv-region sv-block sv-white" id="heedly-features"> <div class="sv-wrap"> <div class="sv-heading"><h2>Clarity where it matters most.</h2><p>From care instructions to compatibility and delivery information, put essential information in front of shoppers without rewriting every product description.</p></div> <div class="sv-feature-grid"> <article class="sv-feature"><span class="sv-feature-icon" aria-hidden="true">!</span><h3>Notices on product pages</h3><p>Add important notices on product pages and the cart page.</p></article> <article class="sv-feature"><span class="sv-feature-icon" aria-hidden="true">◎</span><h3>Target what matters</h3><p>Match alerts to products, collections, tags or vendors instead of showing the same message everywhere.</p></article> <article class="sv-feature"><span class="sv-feature-icon" aria-hidden="true">✓</span><h3>Require acknowledgement</h3><p>Pro can require customers to confirm a notice before completing checkout.</p></article> <article class="sv-feature"><span class="sv-feature-icon" aria-hidden="true">文</span><h3>Support multiple languages</h3><p>Provide translated notices, including right-to-left storefront text.</p></article> <article class="sv-feature"><span class="sv-feature-icon" aria-hidden="true">↗</span><h3>Country targeting</h3><p>Pro can target notices by the visitor's selected country or market.</p></article> <article class="sv-feature"><span class="sv-feature-icon" aria-hidden="true">＋</span><h3>No-code theme setup</h3><p>Add the app blocks through the Shopify theme editor on compatible themes.</p></article> </div> </div> </div>
<div class="sv-region sv-block" id="heedly-pricing"> <div class="sv-wrap"> <div class="sv-heading"><h2>Start free. Upgrade when you need more control.</h2><p>Choose the right plan for your Shopify store.</p></div> <div class="sv-pricing"> <article class="sv-price-card"> <h3>Free</h3> <div class="sv-price">$0 / month</div> <p>For informative product notices.</p> <ul role="list"> <li>Notices on product pages</li><li>Product, collection, tag and vendor targeting</li><li>Translations and RTL support</li> </ul> <a class="sv-btn sv-secondary" href="APP_URL">Install Heedly — Free <span aria-hidden="true">↗</span></a> </article> <article class="sv-price-card sv-pro"> <h3>Pro</h3> <div class="sv-price">$4.99 / month</div> <p>7-day free trial for eligible stores.</p> <ul role="list"> <li>Everything in Free</li><li>Required confirmation before checkout</li><li>Confirmation in the cart page and cart drawer</li><li>Visitor country targeting</li> </ul> <a class="sv-btn" href="APP_URL">Install Heedly — Pro <span aria-hidden="true">↗</span></a> </article> </div> <div class="sv-compare"><table><caption>Free and Pro compared</caption><thead><tr><th scope="col">Feature</th><th scope="col">Free</th><th scope="col">Pro</th></tr></thead><tbody><tr><th scope="row">Notices on product pages</th><td>Yes</td><td>Yes</td></tr><tr><th scope="row">Target products, collections, tags or vendors</th><td>Yes</td><td>Yes</td></tr><tr><th scope="row">Translations, including right-to-left languages</th><td>Yes</td><td>Yes</td></tr><tr><th scope="row">Required confirmation checkbox</th><td><span class="sv-no">No</span></td><td>Yes</td></tr><tr><th scope="row">Confirmation in the cart page and cart drawer</th><td><span class="sv-no">No</span></td><td>Yes</td></tr><tr><th scope="row">Checkout blocked until confirmed, including Buy it now</th><td><span class="sv-no">No</span></td><td>Yes</td></tr><tr><th scope="row">Visitor country targeting</th><td><span class="sv-no">No</span></td><td>Yes</td></tr></tbody></table><p>Free is enough when customers only need to see a notice. Choose Pro when they must accept it before they pay.</p></div> <p class="sv-price-note">Prices in USD, billed through Shopify. Check the App Store for current terms.</p> </div> </div>
<div class="sv-region sv-block sv-white" id="heedly-faq"> <div class="sv-wrap sv-faq"> <h2>Questions before you install?</h2> <div><details><summary>Can I start without paying?</summary><p>Yes. The Free plan includes informational alerts on product pages, targeting and translations. Pro adds mandatory checkout acknowledgement and visitor country targeting.</p></details><details><summary>Does the demo place an order?</summary><p>No. The interactive preview runs entirely on this page and does not send anything to a cart, payment gateway or checkout.</p></details><details><summary>Where does the confirmation appear?</summary><p>On supported product and full cart pages with the app blocks enabled. On compatible themes, Pro can also show it in the sliding cart drawer when the Cart drawer confirmation app embed is enabled. Pro also validates acknowledgement at checkout.</p></details><details><summary>Does Heedly guarantee legal compliance?</summary><p>No. Heedly helps communicate merchant-provided notices. You are responsible for the accuracy and suitability of your warnings.</p></details><details><summary>How do I install it?</summary><p>Open Heedly: Product Warnings in the Shopify App Store, install it, and follow the setup instructions to enable the theme app blocks.</p></details></div> </div> </div>
<section class="sv-region sv-block sv-white" lang="en"><div class="sv-wrap"> <div class="sv-heading"><h2>Free resources for Shopify merchants</h2><p>Write a warning customers can understand, then learn where to display it and when to require confirmation.</p></div> <div class="sv-feature-grid sv-resources"> <a class="sv-feature" href="/pages/product-warning-generator"><h3>Product warning generator</h3><p>Create a ready-to-edit notice in four languages, no sign-up required.</p><span>Open free tool →</span></a> <a class="sv-feature" href="/blogs/shopify-guides/add-product-warnings-shopify"><h3>Add product warnings in Shopify</h3><p>A practical setup checklist for product and full cart pages.</p><span>Read guide →</span></a> <a class="sv-feature" href="/pages/prop-65-warning-generator"><h3>Prop 65 warning generator</h3><p>Draft California Proposition 65 warning text for your product pages, free.</p><span>Open free tool →</span></a> <a class="sv-feature" href="/blogs/shopify-guides"><h3>Shopify merchant guides</h3><p>Examples, acknowledgement and testing before launch.</p><span>Browse guides →</span></a> </div></div></section>
"""

GEN_META = {
    "title": "Free Shopify Product Warning Generator | Heedly",
    "description": "Generate and edit Shopify product warning messages in English, French, German or Spanish. Free, no sign-up. Copy your notice and use it in Heedly.",
}

GENERATOR = """
<section class="sv-region sv-block sv-generator" lang="en" data-sv-generator=""> <div class="sv-wrap"> <div class="sv-heading"> <h1>Free Shopify product warning generator</h1> <p>Create a clear product notice in English, French, German or Spanish. Edit the result, then copy it into your product description or into Heedly.</p> </div> <div class="sv-gen-grid"> <form class="sv-gen-card" data-sv-form=""> <h2>Draft your notice</h2> <div class="sv-field"><label for="sv-language">Notice language</label><select id="sv-language" name="language"><option value="en">English</option><option value="fr">Français</option><option value="de">Deutsch</option><option value="es">Español</option></select></div> <div class="sv-field"><label for="sv-category">Notice type</label><select id="sv-category" name="category"><option value="care">Care instructions</option><option value="shipping">Shipping information</option><option value="compat">Compatibility</option><option value="custom">Personalization</option></select></div> <div class="sv-field"><label for="sv-product">Product name (optional)</label><input id="sv-product" name="product" maxlength="160" placeholder="e.g. Custom mug"></div> <div class="sv-field"><label for="sv-note">Specific details (optional, in the selected language)</label><textarea id="sv-note" name="note" rows="3" maxlength="600" placeholder="Add verified product-specific information"></textarea></div> <button class="sv-btn" type="submit">Generate notice</button> <p class="sv-gen-small">Your inputs stay in your browser. The generator does not send them to a server.</p> </form> <div class="sv-gen-card sv-gen-result"> <h2>Your product notice</h2> <div class="sv-field"><label for="sv-output">Editable text</label><textarea id="sv-output" data-sv-output="" rows="8">Important information

Please follow the care instructions provided with this product.</textarea></div> <div class="sv-actions"><button class="sv-btn" type="button" data-sv-copy="">Copy notice</button><a class="sv-btn sv-secondary" href="APP_URL">Use Heedly on Shopify ↗</a></div> <p class="sv-status" data-sv-status="" aria-live="polite">Ready to edit or copy.</p> <p class="sv-gen-small">Review the draft for accuracy. These templates are general starting points, not safety instructions or legal advice.</p> </div> </div> <div class="sv-gen-more"><h2>From text to checkout</h2><p>Heedly displays targeted product and cart warnings. Its free plan covers informative alerts; Pro can require customer acknowledgement at checkout. Read the <a href="/blogs/shopify-guides">Shopify merchant guides</a> or <a href="/#heedly-demo">try the interactive demo</a>.</p></div> </div> </section>
"""

CONTACT_META = {
    "title": "Contact – Heedly",
    "description": "Contact the Heedly team about Heedly: Product Warnings for Shopify.",
}

CONTACT = """
<section class="sv-region sv-block sv-contact" lang="en"> <div class="sv-wrap"> <div class="sv-heading"> <h1>Contact</h1> <p>Questions about Heedly: Product Warnings, setup on your theme, or your plan? Write to us by email.</p> </div> <div class="sv-gen-card" style="max-width:640px"> <h2>Email</h2> <p><a href="mailto:SUPPORT_EMAIL">SUPPORT_EMAIL</a></p> <p class="sv-gen-small">Please include your store's myshopify.com address and, if relevant, the product or page concerned.</p> </div> </div> </section>
"""

GUIDES_META = {
    "title": "Shopify merchant guides – Heedly",
    "description": "Practical Shopify product warning examples, setup instructions and checkout testing in English, French, German and Spanish.",
}

GUIDES_INDEX = """
<section class="sv-region sv-block" lang="en"><div class="sv-wrap"> <div class="sv-heading"><h1>Shopify merchant guides</h1><p>Practical product warning examples, setup instructions and checkout testing in English, French, German and Spanish.</p><div class="sv-actions"><a class="sv-btn" href="/pages/product-warning-generator">Generate a product notice</a></div></div> <div class="sv-feature-grid sv-resources sv-guide-grid"> <a class="sv-feature" href="/blogs/shopify-guides/prop-65-warning-online-store" lang="en"><h2>Prop 65 warnings for online stores: what to show and where</h2><p>The 2025 safe harbor wording, short-form changes and where to place a California warning on a product page.</p><span>Read guide →</span></a> <a class="sv-feature" href="/blogs/shopify-guides/anadir-avisos-producto-shopify" lang="es"><h2>Cómo añadir avisos de producto en Shopify</h2><p>Aprende a mostrar avisos de producto relevantes en Shopify, redactar mensajes claros y probar una confirmación antes de finalizar la compra.</p><span>Leer la guía →</span></a> <a class="sv-feature" href="/blogs/shopify-guides/produkthinweise-shopify-hinzufuegen" lang="de"><h2>Produkthinweise in Shopify hinzufügen und testen</h2><p>So zeigen Sie gezielte Produkthinweise in Shopify an, formulieren verständliche Texte und testen eine erforderliche Bestätigung vor dem Checkout.</p><span>Leitfaden lesen →</span></a> <a class="sv-feature" href="/blogs/shopify-guides/ajouter-avertissement-produit-shopify" lang="fr"><h2>Comment ajouter un avertissement produit sur Shopify ?</h2><p>Découvrez comment afficher des avertissements produit ciblés sur Shopify, rédiger des messages clairs et tester la confirmation avant paiement.</p><span>Lire le guide →</span></a> <a class="sv-feature" href="/blogs/shopify-guides/product-warning-examples-shopify" lang="en"><h2>Product warning examples for Shopify stores: 4 useful templates</h2><p>Four practical Shopify product notice examples for care, shipping, compatibility and personalization, with tips for making messages specific.</p><span>Read guide →</span></a> <a class="sv-feature" href="/blogs/shopify-guides/require-customer-acknowledgement-shopify" lang="en"><h2>How to require customer acknowledgement before checkout on Shopify</h2><p>Understand the difference between informative product notices and required acknowledgement, with a Shopify checkout testing checklist.</p><span>Read guide →</span></a> <a class="sv-feature" href="/blogs/shopify-guides/add-product-warnings-shopify" lang="en"><h2>How to add product warnings in Shopify</h2><p>Learn where to display Shopify product warnings, how to target the right products, and how to test them before launch.</p><span>Read guide →</span></a> </div> </div></section>
"""

# slug -> (lang, title tag, description, h1, back link text, body html)
GUIDES = {
"add-product-warnings-shopify": ("en", "How to add product warnings in Shopify – Heedly",
 "Learn where to display Shopify product warnings, how to target the right products, and how to test them before launch.",
 "How to add product warnings in Shopify", "← All guides",
 """<p>A product warning is useful when a shopper needs to know something before deciding to buy: a compatibility requirement, a delivery constraint, a care instruction, or a detail about personalization. The best warning is specific, visible and relevant to that product. Here's a practical setup method for Shopify stores.</p> <h2>1. Decide what deserves a warning</h2> <p>Start with the questions customers actually ask. Does an item require a specific accessory? Does customization add production time? Is there a verified care instruction? Put ordinary features in the product description and reserve notices for information that could change a buying decision. Avoid generic warnings such as “read carefully” that do not explain what matters.</p> <h2>2. Select the right location</h2> <ul> <li> <strong>Product page:</strong> place the notice near the product details or purchase controls.</li> <li> <strong>Full cart page:</strong> repeat essential notices so shoppers can review their selection before checkout.</li> <li> <strong>Checkout:</strong> if acknowledgement is genuinely necessary, use a supported validation mechanism rather than relying solely on a visual notice.</li> </ul> <p>Remember that a sliding cart drawer and a full cart page are different parts of a theme. Verify both on your store. A checkbox visible on one does not automatically appear on the other.</p> <h2>3. Write a short, actionable message</h2> <p>For a custom item, for example: “Please review the spelling and personalization details before ordering.” For an accessory: “Check the dimensions and compatibility with your equipment before ordering.” Add actual dimensions or model details where they are documented. Use the <a href="/pages/product-warning-generator">free warning generator</a> to draft a message in four languages, then verify every detail.</p> <h2>4. Target the relevant products</h2> <p>When using <a href="APP_URL">Heedly: Product Warnings</a>, create an alert and select the products, collections, tags or vendors that match it. Do not select all products if the notice applies to only one category. Add translations for the languages you serve. On a compatible theme, enable the relevant app blocks using the theme editor.</p> <h2>5. Test like a customer</h2> <ol> <li>Open an affected product and check the warning on desktop and mobile.</li> <li>Open an unrelated product and make sure it does not display the warning.</li> <li>If confirmation is required, add an affected item to the cart and check the full cart page.</li> <li>If confirmation is required, test without confirmation, then confirm and complete a test order.</li> <li>Test removal, quantity changes and any express checkout paths used by your customers.</li> </ol> <p>Keep test payments separate from live payments, and restore normal payment settings after testing. Test all relevant themes and payment flows before relying on them.</p> <h2>What can you do for free?</h2> <p>Heedly's Free plan covers informative alerts and product targeting. Pro adds mandatory customer acknowledgement at checkout and targeting by the visitor's selected country or market. On compatible themes, Pro can also show the confirmation checkbox in the sliding cart drawer through the Cart drawer confirmation app embed.</p> <p><a href="APP_URL">See Heedly in the Shopify App Store</a> or <a href="/blogs/shopify-guides/require-customer-acknowledgement-shopify">read the checkout acknowledgement guide</a>.</p>"""),
"require-customer-acknowledgement-shopify": ("en", "How to require customer acknowledgement before checkout on Shopify – Heedly",
 "Understand the difference between informative product notices and required acknowledgement, with a Shopify checkout testing checklist.",
 "How to require customer acknowledgement before checkout on Shopify", "← All guides",
 """<p>Some products need more than a notice. When customers must acknowledge a specific detail before they finish an order, merchants need to understand the difference between displaying a checkbox and validating that acknowledgement at checkout.</p> <h2>Informative notice or required acknowledgement?</h2> <p>An informative notice communicates a detail without interrupting purchase. It is often enough for general care, dispatch estimates or a compatibility reminder. A required acknowledgement adds friction, so reserve it for a meaningful reason. Do not treat a checkbox as a replacement for legally required information, product labels, or customer rights.</p> <h2>Where confirmation fits in the purchase flow</h2> <p>On compatible Shopify themes, a product-page checkbox helps customers review the notice while choosing a product. A full cart-page checkbox can help customers review outstanding notices. But a front-end checkbox alone is not proof that the checkout enforces the rule. Test the final checkout itself, including alternate purchase paths.</p> <h2>Set up an acknowledgement rule with Heedly</h2> <ol> <li>Install <a href="APP_URL">Heedly: Product Warnings</a> and choose the Pro plan if the acknowledgement feature is needed.</li> <li>Create a precise notice and select the products to which it applies. Use the <a href="/pages/product-warning-generator">free generator</a> if a starting draft is helpful.</li> <li>Enable required confirmation in the alert and save it.</li> <li>Enable the supported app blocks in the theme editor for product and full cart pages.</li> <li>Preview the store and confirm that the notice appears on the intended product, in the intended language.</li> </ol> <h2>A test matrix for checkout</h2> <table> <thead><tr> <th scope="col">Scenario</th> <th scope="col">Expected result</th> </tr></thead> <tbody> <tr> <td>Relevant product without acknowledgement</td> <td>Checkout completion is prevented by the active rule.</td> </tr> <tr> <td>Relevant product with acknowledgement</td> <td>Checkout can proceed if all other requirements are met.</td> </tr> <tr> <td>Customer removes acknowledgement</td> <td>The previously accepted rule no longer satisfies confirmation.</td> </tr> <tr> <td>Unrelated product</td> <td>No unnecessary acknowledgement is required.</td> </tr> </tbody> </table> <p>Run each scenario separately with the live theme configuration and a suitable test payment gateway. Verify the resulting test order in Shopify admin for the positive case. Do not infer Apple Pay, Google Pay or PayPal compatibility from a successful card-only test.</p> <h2>Cart drawer and country targeting</h2> <p>Heedly supports confirmation blocks on supported product and full cart pages. On compatible themes, the Cart drawer confirmation app embed (Pro) also shows the checkbox inside the sliding cart drawer; test your own drawer before relying on it. Pro country targeting uses the visitor's selected country or market, not a guaranteed shipping-destination check. Confirm the experience in each market before relying on it.</p> <h2>Keep notices maintainable</h2> <p>Document your wording and why each confirmation is necessary. When updating a warning, review the affected products. A customer's acknowledgement of a notice does not establish that the text is legally sufficient or that all disputes can be prevented.</p> <p><a href="APP_URL">View Heedly on Shopify</a> · <a href="/blogs/shopify-guides/add-product-warnings-shopify">Product warning setup guide</a></p>"""),
"product-warning-examples-shopify": ("en", "Product warning examples for Shopify stores: 4 useful templates – Heedly",
 "Four practical Shopify product notice examples for care, shipping, compatibility and personalization, with tips for making messages specific.",
 "Product warning examples for Shopify stores: 4 useful templates", "← All guides",
 """<p>Good product notices speak plainly. A warning should explain what the shopper needs to know, why it is relevant and what action to take. Here are four general examples that you can adapt to your own verified product details.</p> <h2>1. Product care</h2> <blockquote><p>Please follow the care instructions provided with this product.</p></blockquote> <p>This is a starting point for craftsmanship, reusable accessories or textiles. Replace generic language with verified care instructions for that exact item. Do not invent wash temperatures, chemical compatibility or safety certifications.</p> <h2>2. Shipping and dispatch</h2> <blockquote><p>Please check the stated dispatch and delivery estimates before ordering.</p></blockquote> <p>Use this when production, backorders or special shipping constraints can affect delivery. State real lead times, distinguish dispatch from delivery, and update the notice when your situation changes. Avoid promising dates you cannot verify.</p> <h2>3. Compatibility</h2> <blockquote><p>Please verify the dimensions and compatibility with your equipment before ordering.</p></blockquote> <p>Use it for accessories, replacement parts or products that have specific fit requirements. Add the supported dimensions, model references or other confirmed details. A broad disclaimer should not substitute for an accurate compatibility description.</p> <h2>4. Personalization</h2> <blockquote><p>Please review your personalization details before placing your order.</p></blockquote> <p>Use it when the merchant prints a name, image or customer-provided text on the product. Make it clear what the shopper should verify, such as spelling, capital letters or the correct selection. Do not claim that a general checkbox removes customers' rights.</p> <h2>How to improve these examples</h2> <ul> <li>Use one concise heading and one or two specific sentences.</li> <li>Place the most important information first.</li> <li>Target only products for which the notice makes sense.</li> <li>Translate each message for your actual storefront languages and verify translations.</li> <li>Use mandatory acknowledgement only when it is proportionate to the information.</li> </ul> <p>For safety-critical information or regulated products, obtain the appropriate product documentation and specialist review. These examples are not product safety instructions or legal advice.</p> <h2>Generate your own notice in four languages</h2> <p>Our <a href="/pages/product-warning-generator">free Shopify product warning generator</a> creates editable English, French, German and Spanish drafts. No sign-up is needed. Copy your final text into your store or use <a href="APP_URL">Heedly: Product Warnings</a> to target relevant products and display notices on supported product and full cart pages.</p> <p>Need help with placement? Read <a href="/blogs/shopify-guides/add-product-warnings-shopify">the installation checklist</a>.</p>"""),
"ajouter-avertissement-produit-shopify": ("fr", "Comment ajouter un avertissement produit sur Shopify ? – Heedly",
 "Découvrez comment afficher des avertissements produit ciblés sur Shopify, rédiger des messages clairs et tester la confirmation avant paiement.",
 "Comment ajouter un avertissement produit sur Shopify ?", "← Tous les guides",
 """<p>Un avertissement produit peut être utile lorsqu'une information risque de modifier la décision d'achat : entretien particulier, compatibilité, délai de fabrication ou personnalisation. L'objectif est de transmettre un message précis au bon moment, sans multiplier les obstacles inutiles.</p> <h2>Choisir les informations importantes</h2> <p>Privilégiez les informations propres au produit. Un accessoire peut nécessiter des dimensions compatibles ; un article personnalisé demande de vérifier le texte fourni. Évitez les avertissements vagues qui ne disent pas au client ce qu'il doit vérifier.</p> <h2>Afficher le message au bon endroit</h2> <p>La fiche produit permet d'informer le client avant l'ajout au panier. La page panier complète permet de revoir les informations importantes avant le paiement. Le panier coulissant est un élément distinct du thème : vérifiez son fonctionnement séparément.</p> <h2>Rédiger un texte adapté</h2> <p>Exemple pour la personnalisation : « Veuillez vérifier vos informations de personnalisation avant de passer commande. » Pour la compatibilité : « Veuillez vérifier les dimensions et la compatibilité avec votre équipement avant de commander. » Complétez ces exemples uniquement avec des informations vérifiées. Notre <a href="/pages/product-warning-generator">générateur gratuit</a> produit des textes modifiables en français, anglais, allemand et espagnol.</p> <h2>Installer Heedly et cibler les produits</h2> <ol> <li>Ouvrez <a href="APP_URL">Heedly: Product Warnings</a> dans le Shopify App Store.</li> <li>Créez un avertissement et choisissez les produits, collections, tags ou fournisseurs concernés.</li> <li>Dans l'éditeur de thème, ajoutez les blocs de l'application sur les pages compatibles.</li> <li>Vérifiez l'affichage sur ordinateur et mobile, ainsi que sur la page panier complète.</li> </ol> <h2>Faut-il rendre l'acceptation obligatoire ?</h2> <p>L'offre gratuite de Heedly permet d'afficher des alertes informatives. L'offre Pro ajoute la possibilité d'exiger la confirmation du client avant la finalisation du paiement et de cibler le pays ou marché sélectionné par le visiteur. Le ciblage ne constitue pas un contrôle garanti de l'adresse de livraison. Sur les thèmes compatibles, l'offre Pro peut aussi afficher la case de confirmation dans le panier coulissant grâce à l'intégration d'application « Cart drawer confirmation ».</p> <h2>Tester avant la mise en ligne</h2> <p>Vérifiez l'absence de message sur les produits non concernés. Pour une alerte obligatoire, essayez sans confirmation, puis confirmez et réalisez une commande de test complète. Vérifiez le résultat dans Shopify. Testez séparément les moyens de paiement et les parcours accélérés proposés à vos clients.</p> <p>Les avertissements ne remplacent ni les informations obligatoires ni les consignes de sécurité validées. <a href="APP_URL">Découvrir Heedly sur Shopify</a> ou <a href="/blogs/shopify-guides">consulter les autres guides</a>.</p>"""),
"produkthinweise-shopify-hinzufuegen": ("de", "Produkthinweise in Shopify hinzufügen und testen – Heedly",
 "So zeigen Sie gezielte Produkthinweise in Shopify an, formulieren verständliche Texte und testen eine erforderliche Bestätigung vor dem Checkout.",
 "Produkthinweise in Shopify hinzufügen und testen", "← Alle Leitfäden",
 """<p>Ein Produkthinweis hilft Kunden, eine wichtige Information vor der Bestellung zu prüfen. Dazu zählen beispielsweise Pflegehinweise, Angaben zur Kompatibilität, Lieferzeiten oder Informationen zur Personalisierung. Der Hinweis sollte konkret sein und nur bei den betroffenen Produkten erscheinen.</p> <h2>Welche Informationen sind wichtig?</h2> <p>Beginnen Sie mit häufigen Kundenfragen. Welche Abmessungen müssen stimmen? Welche Angaben benötigt eine personalisierte Bestellung? Verwenden Sie nur bestätigte Informationen. Ein allgemeiner Hinweis ersetzt keine korrekten Produkteigenschaften oder vorgeschriebenen Informationen.</p> <h2>Formulieren Sie den Hinweis verständlich</h2> <p>Beispiel für Personalisierung: „Bitte prüfen Sie Ihre Personalisierungsangaben vor der Bestellung.“ Für Zubehör: „Bitte prüfen Sie vor der Bestellung die Maße und die Kompatibilität mit Ihrer Ausstattung.“ Ergänzen Sie konkrete Details des jeweiligen Produkts. Der <a href="/pages/product-warning-generator">kostenlose Hinweisgenerator</a> erstellt bearbeitbare Entwürfe auf Deutsch, Englisch, Französisch und Spanisch.</p> <h2>Mit Heedly in Shopify einrichten</h2> <ol> <li>Installieren Sie <a href="APP_URL">Heedly: Product Warnings</a> aus dem Shopify App Store.</li> <li>Erstellen Sie den Hinweis und wählen Sie die betroffenen Produkte, Kollektionen, Tags oder Anbieter aus.</li> <li>Fügen Sie die passenden App-Blöcke im Theme-Editor auf unterstützten Produkt- und Warenkorbseiten hinzu.</li> <li>Prüfen Sie die Darstellung auf Desktop und Mobilgeräten.</li> </ol> <h2>Wann ist eine Bestätigung erforderlich?</h2> <p>Der kostenlose Tarif von Heedly unterstützt unbegrenzt informative Hinweise. Pro ermöglicht erforderliche Kundenbestätigungen vor Abschluss des Checkouts sowie die Ausrichtung nach dem ausgewählten Besucherland oder Markt. Auf kompatiblen Themes kann Pro die Bestätigungs-Checkbox über die App-Einbettung „Cart drawer confirmation“ auch im ausklappbaren Warenkorb anzeigen. Die Länderausrichtung ist keine garantierte Prüfung der Lieferadresse.</p> <h2>Vor dem Start testen</h2> <p>Prüfen Sie ein betroffenes und ein nicht betroffenes Produkt. Testen Sie bei erforderlicher Bestätigung den Checkout ohne Bestätigung und anschließend mit Bestätigung bis zu einer vollständigen Testbestellung. Prüfen Sie eingesetzte Zahlungsarten separat. Bei sicherheitsrelevanten oder regulierten Produkten benötigen Sie verifizierte Produktinformationen und gegebenenfalls fachliche Beratung.</p> <p><a href="APP_URL">Heedly im Shopify App Store ansehen</a> · <a href="/blogs/shopify-guides">Weitere Händlerleitfäden</a></p>"""),
"anadir-avisos-producto-shopify": ("es", "Cómo añadir avisos de producto en Shopify – Heedly",
 "Aprende a mostrar avisos de producto relevantes en Shopify, redactar mensajes claros y probar una confirmación antes de finalizar la compra.",
 "Cómo añadir avisos de producto en Shopify", "← Todas las guías",
 """<p>Un aviso de producto permite comunicar información que el cliente debería conocer antes de comprar: instrucciones de cuidado, compatibilidad, plazos de envío o datos de personalización. Un buen aviso es concreto, visible y relevante para el artículo.</p> <h2>Elige la información que merece un aviso</h2> <p>Empieza por las preguntas frecuentes de tus clientes. ¿Hay un modelo compatible específico? ¿El producto se fabrica bajo pedido? ¿El cliente debe revisar el texto personalizado? Utiliza información verificada y evita avisos genéricos que no indiquen qué comprobar.</p> <h2>Redacta un mensaje fácil de entender</h2> <p>Para un producto personalizado: «Revisa los datos de personalización antes de realizar el pedido». Para accesorios: «Comprueba las dimensiones y la compatibilidad con tu equipo antes de realizar el pedido». Añade los datos concretos del producto. Nuestro <a href="/pages/product-warning-generator">generador gratuito de avisos</a> ofrece borradores editables en español, inglés, francés y alemán.</p> <h2>Configura Heedly en Shopify</h2> <ol> <li>Instala <a href="APP_URL">Heedly: Product Warnings</a> desde Shopify App Store.</li> <li>Crea el aviso y selecciona los productos, colecciones, etiquetas o proveedores correspondientes.</li> <li>Activa los bloques de la aplicación en el editor de un tema compatible, en la página de producto y la página completa del carrito.</li> <li>Comprueba el resultado en ordenador y móvil.</li> </ol> <h2>Cuándo pedir una confirmación</h2> <p>El plan gratuito permite crear avisos informativos ilimitados. Pro permite exigir la confirmación del cliente antes de completar el checkout y dirigir avisos al país o mercado seleccionado por el visitante. Esta selección no equivale a una comprobación garantizada de la dirección de entrega. En temas compatibles, Pro también puede mostrar la casilla de confirmación en el carrito lateral deslizante mediante la inserción de aplicación «Cart drawer confirmation».</p> <h2>Prueba el proceso de compra</h2> <p>Comprueba un producto afectado y otro no afectado. Si el aviso requiere confirmación, prueba el proceso sin aceptarlo y luego completa un pedido de prueba tras aceptarlo. Comprueba los medios de pago por separado. Los avisos generales no sustituyen la documentación de seguridad ni las obligaciones de información.</p> <p><a href="APP_URL">Ver Heedly en Shopify App Store</a> · <a href="/blogs/shopify-guides">Consultar las demás guías</a></p>"""),
}

# Translations of the same "add product warnings" guide, linked with hreflang.
HREFLANG_GROUP = {
    "en": "add-product-warnings-shopify",
    "fr": "ajouter-avertissement-produit-shopify",
    "de": "produkthinweise-shopify-hinzufuegen",
    "es": "anadir-avisos-producto-shopify",
}

P65_META = {
    "title": "Free Prop 65 Warning Generator for Online Stores | Heedly",
    "description": "Draft California Proposition 65 warning text for your product pages: cancer, reproductive harm or both, long or short form. Free, no sign-up, runs in your browser.",
}

P65_TOOL = """
<section class="sv-region sv-block sv-generator" lang="en" data-p65=""> <div class="sv-wrap"> <div class="sv-heading"> <h1>Free Prop 65 warning generator</h1> <p>Draft California Proposition 65 warning text for an online product page, based on the safe harbor wording in the regulations that took effect on January 1, 2025. Then show it on the right products with Heedly.</p> </div> <div class="sv-gen-grid"> <form class="sv-gen-card" data-p65-form=""> <h2>Your product</h2> <div class="sv-field"><label for="p65-endpoint">Type of harm</label><select id="p65-endpoint" name="endpoint"><option value="cancer">Cancer</option><option value="repro">Reproductive harm</option><option value="both">One chemical listed for both</option><option value="separate">Cancer and reproductive harm (different chemicals)</option></select></div> <div class="sv-field"><label for="p65-chemical">Listed chemical name(s), separated by commas</label><input id="p65-chemical" name="chemical" maxlength="200" placeholder="e.g. lead" required></div> <div class="sv-field" data-p65-second="" hidden><label for="p65-chemical2">Chemical(s) for reproductive harm</label><input id="p65-chemical2" name="chemical2" maxlength="200" placeholder="e.g. DEHP"></div> <div class="sv-field"><label for="p65-format">Warning format</label><select id="p65-format" name="format"><option value="long">Long form (full warning)</option><option value="short">Short form</option></select></div> <div class="sv-field"><label for="p65-signal">Signal word</label><select id="p65-signal" name="signal"><option value="WARNING">WARNING</option><option value="CA WARNING">CA WARNING</option><option value="CALIFORNIA WARNING">CALIFORNIA WARNING</option></select></div> <button class="sv-btn" type="submit">Generate warning</button> <p class="sv-gen-small">Your inputs stay in your browser. Nothing is sent to a server.</p> </form> <div class="sv-gen-card sv-gen-result"> <h2>Warning text</h2> <div class="sv-field"><label for="p65-output">Editable text</label><textarea id="p65-output" data-p65-output="" rows="7">WARNING: This product can expose you to lead, which is known to the State of California to cause cancer. For more information go to www.P65Warnings.ca.gov.</textarea></div> <div class="sv-actions"><button class="sv-btn" type="button" data-p65-copy="">Copy warning</button><a class="sv-btn sv-secondary" href="APP_URL">Show it with Heedly ↗</a></div> <p class="sv-status" data-p65-status="" aria-live="polite">Ready to edit or copy.</p> <p class="sv-gen-small">This tool drafts text from the regulation's templates. It does not tell you whether your product needs a warning, which chemicals to name, or whether a warning is sufficient. That depends on your product and supply chain; check with your supplier or a Prop 65 specialist. Not legal advice.</p> </div> </div> <div class="sv-gen-more"><h2>Where the warning goes online</h2><p>For internet sales, the safe harbor methods are a warning on the product display page, a clearly marked "WARNING" link on that page, or a warning shown prominently before the purchase is completed. Read the <a href="/blogs/shopify-guides/prop-65-warning-online-store">Prop 65 guide for online stores</a>.</p></div> </div> </section>
"""

GUIDES["prop-65-warning-online-store"] = ("en",
 "Prop 65 warnings for online stores: what to show and where (2025 rules) – Heedly",
 "How California Proposition 65 warnings work for products sold online: the 2025 safe harbor wording, short-form changes, where to place the warning, and how to show it with Heedly.",
 "Prop 65 warnings for online stores: what to show and where", "← All guides",
 """<p>If you sell products that can reach customers in California, Proposition 65 may require a warning before the purchase when a product can expose people to a chemical on the state's list. Amendments to the safe harbor warning regulations took effect on January 1, 2025, with a transition period until January 1, 2028. This guide explains the practical parts for an online store. It is general information, not legal advice.</p> <h2>Does your product need a warning?</h2> <p>That question belongs to your product data, not to your store software. Ask your manufacturer or supplier whether the product can cause an exposure to a listed chemical, and whether they already provide a Proposition 65 warning on the label. Businesses with fewer than 10 employees are generally exempt from the warning requirement, but retailers often receive warning instructions from manufacturers. When in doubt, ask a Prop 65 specialist.</p> <h2>What the warning says (long form)</h2> <p>The safe harbor long-form warning names at least one listed chemical. For a cancer warning it reads like this:</p> <blockquote><p>WARNING: This product can expose you to chemicals including [chemical], which is known to the State of California to cause cancer. For more information go to www.P65Warnings.ca.gov.</p></blockquote> <p>For reproductive harm, the end becomes "known to the State of California to cause birth defects or other reproductive harm." When one chemical is listed for both, the text says "to cause cancer and birth defects or other reproductive harm." The signal word can be WARNING, CA WARNING or CALIFORNIA WARNING. The safe harbor content also includes the official warning symbol, a black exclamation point in a yellow triangle.</p> <h2>What changed in the short form</h2> <p>The short-form warning, originally designed for small labels, must now name at least one chemical, for example: "WARNING: Cancer risk from exposure to [chemical]. See www.P65Warnings.ca.gov." Products manufactured and labeled before January 1, 2028 may keep the older short-form content. Check the regulation text for which products may use the short form at all.</p> <h2>Where the warning goes on a website</h2> <p>For internet purchases, the safe harbor methods are:</p> <ol> <li>The warning on the product display page.</li> <li>A clearly marked hyperlink on the product display page, using the word WARNING, CA WARNING or CALIFORNIA WARNING, that leads to the warning.</li> <li>A warning otherwise prominently displayed to the buyer before they complete the purchase. A warning that buyers must search for in the general content of the site is not prominent.</li> </ol> <p>A warning hidden in a footer, a policy page or a single sitewide banner usually does not meet these methods. Show it on the products concerned.</p> <h2>Showing Prop 65 warnings with Heedly</h2> <ol> <li>Draft the text with the <a href="/pages/prop-65-warning-generator">free Prop 65 warning generator</a>, using chemical names confirmed by your supplier.</li> <li>In <a href="APP_URL">Heedly: Product Warnings</a>, create an alert with that text and target only the products concerned, by product, collection, tag or vendor. A "prop65" tag on your products is an easy way to keep the list current.</li> <li>Enable the Heedly product block on your product template so the warning appears on the product display page, and the cart block if you also want it in the cart.</li> <li>With Pro, you can require customers to tick a confirmation before checkout and limit the notice to visitors from the United States. Heedly targets by country, not by state.</li> </ol> <p>Heedly shows a generic warning icon, not the official Prop 65 symbol. If your counsel requires the symbol next to the text, check how your product page displays it before relying on Heedly alone.</p> <h2>Checklist before going live</h2> <ul> <li>Chemical names come from your supplier or test results, not from guesswork.</li> <li>The warning appears on every affected product page, on desktop and mobile.</li> <li>Unaffected products do not show it.</li> <li>You keep a record of the wording and when it was published.</li> </ul> <p>Official sources: the <a href="https://www.p65warnings.ca.gov/">Proposition 65 warnings website</a> and the <a href="https://oehha.ca.gov/proposition-65/crnr/proposition-65-clear-and-reasonable-warnings-safe-harbor-methods-and-content">OEHHA rulemaking page</a>.</p>""")

# --- US-intent guides (added 2026-12-21) ---------------------------------------
GUIDES["final-sale-notice-online-store"] = (
    "en",
    "Final sale and no-returns notices for online stores (US guide) – Heedly",
    "How to show a final sale or no-returns notice before purchase in a US online store: California's posting rule, Shopify final sale items, wording examples and a checklist.",
    "Final sale and no-returns notices: how to show them before the purchase",
    "← All guides",
    """<p>Clearance items, custom orders, perishables and personal care products are often sold as final sale. The rule that keeps those sales clean is simple: the customer should see the policy before buying, next to the product, not only in a footer link. This guide covers the US side. It is general information, not legal advice.</p>
<h2>Why placement matters in the US</h2>
<p>There is no single federal rule that forces a store to accept returns, but several states regulate how a limited policy is disclosed. California is the usual reference. Under Civil Code section 1723, a retail seller whose policy is less generous than a full refund, credit or exchange within seven days of purchase with proof of purchase must display that policy conspicuously. If a seller fails to do so, the customer can return the goods with proof of purchase for a full refund within 30 days. The California Department of Consumer Affairs publishes a short legal guide on this rule, including the goods it does not cover.</p>
<p>California's Business and Professions Code section 17538 also requires online sellers to disclose their refund policy before the purchase. Other states have their own rules, so check the states you ship to most.</p>
<p>A final sale label never removes rights for defective goods. Implied warranties still apply in many states even when an item cannot be returned for a change of mind.</p>
<h2>Mark the items in Shopify first</h2>
<p>Shopify return rules let you mark products or collections as final sale (Settings &gt; Policies &gt; Return rules). Customers then cannot request a self-serve return for those items. That controls the return process after the sale. It does not tell the shopper anything on the product page, which is where the decision is made.</p>
<h2>Show the notice where the customer decides</h2>
<ul>
<li><strong>Product page:</strong> next to the price or the Add to cart button, not inside a collapsed tab.</li>
<li><strong>Cart:</strong> repeated on the line item, because shoppers often add items from collection pages or quick view.</li>
<li><strong>Policy page:</strong> your written refund policy should list the same categories with the same words.</li>
</ul>
<h2>Wording examples</h2>
<blockquote><p>Final sale: this item can't be returned or exchanged. Damaged or defective? Contact us within 7 days of delivery.</p></blockquote>
<blockquote><p>Made to order: production starts after payment, so this item can't be canceled or returned once ordered.</p></blockquote>
<blockquote><p>Clearance: all sales are final. Check the size chart before ordering.</p></blockquote>
<p>Keep it short, say what the customer can still do, and use the same wording everywhere. Our <a href="/pages/product-warning-generator">free product warning generator</a> drafts these notices in four languages.</p>
<h2>When to ask for an explicit confirmation</h2>
<p>A visible notice is enough for most clearance items. For expensive custom work, a required checkbox gives you a clearer record that the customer saw the condition. Heedly shows the notice on the product page and in the cart on the products you choose, and on the Pro plan it can require the customer to confirm it before checkout. Checkout stays blocked until they confirm, including with Buy it now. See <a href="/blogs/shopify-guides/require-customer-acknowledgement-shopify">how required acknowledgement works</a>.</p>
<h2>Checklist</h2>
<ul>
<li>Final sale items marked in Shopify return rules.</li>
<li>Notice visible on the product page without clicking.</li>
<li>Notice repeated in the cart.</li>
<li>Refund policy page uses the same categories and words.</li>
<li>Defective item process stated.</li>
<li>Test with a real product before launch, including Buy it now.</li>
</ul>
<h2>Video walkthrough</h2>
<p>See the whole setup in 90 seconds: <a href="https://youtu.be/xGJmBxxGzAI">watch the tutorial on YouTube</a>.</p>
<p><a class="sv-btn" href="APP_URL">Add a final sale notice with Heedly</a></p>
<p><small>Sources: California Department of Consumer Affairs, Legal Guide S-6 (Display of Return Policy by Retail Sellers); California Civil Code § 1723; Shopify Help Center, return and cancellation rules.</small></p>""",
)

GUIDES["pre-order-shipping-notice"] = (
    "en",
    "Pre-order and ship-date notices: the FTC 30-day rule for online stores – Heedly",
    "What the FTC Mail, Internet or Telephone Order Merchandise Rule means for pre-orders and long lead times, and how to state a ship date on the product page.",
    "Pre-orders and long lead times: how to state a ship date customers can rely on",
    "← All guides",
    """<p>Pre-orders, backorders and made-to-order products all raise the same question: when will it ship? In the US, the answer you give on the product page is not just marketing copy. This guide explains the federal rule and how to show a clear ship date. It is general information, not legal advice.</p>
<h2>The FTC rule in brief</h2>
<p>The FTC's Mail, Internet, or Telephone Order Merchandise Rule (16 CFR Part 435) applies to orders placed online. When you state a shipping time, you need a reasonable basis to believe you can meet it. If you state no time, you need a reasonable basis to believe you can ship within 30 days, which is why it is often called the 30-day rule.</p>
<p>If you then learn you cannot ship on time, you must tell the customer before the promised date, give a revised date when you have one, and offer the choice to accept the delay or cancel for a prompt refund. If you can neither ship nor send that notice in time, the order must be canceled and refunded. The FTC business guide gives sample wording for these delay notices.</p>
<h2>What this means for a pre-order page</h2>
<ul>
<li><strong>State the ship window clearly.</strong> "Ships in March 2027" or "Ships 3 to 4 weeks after your order" is better than "coming soon", because without a stated time the 30-day default applies.</li>
<li><strong>Use a date you can defend.</strong> Base it on your supplier's confirmed date plus a margin.</li>
<li><strong>Show it next to the button, not only in the description.</strong> Customers buying several items may not read the full text.</li>
<li><strong>Repeat it in the cart.</strong> A mixed cart with in-stock and pre-order items is the usual source of complaints.</li>
<li><strong>Plan the delay notice now.</strong> Write the email that offers "accept the new date or cancel for a full refund" before you need it.</li>
</ul>
<h2>Wording examples</h2>
<blockquote><p>Pre-order: ships by March 15, 2027. Items in the same order ship together unless you choose split shipping.</p></blockquote>
<blockquote><p>Made to order: ships 3 to 4 weeks after payment. We'll email you if anything changes, and you can cancel for a full refund.</p></blockquote>
<h2>Asking the customer to confirm the date</h2>
<p>For long lead times, a required confirmation reduces "where is my order" tickets and disputes. Heedly can show the ship-date notice on the product page and in the cart, and on the Pro plan require the customer to tick a confirmation before checkout. Checkout stays blocked until they confirm, including with Buy it now. You can target the notice to pre-order products only, and to US visitors only if you sell internationally.</p>
<p>A confirmation does not replace the FTC obligations above: if the date slips, you still owe the customer a delay notice and the option to cancel.</p>
<h2>Checklist</h2>
<ul>
<li>Ship date or window stated on every pre-order product.</li>
<li>Date based on a confirmed supplier schedule.</li>
<li>Notice repeated in the cart for mixed orders.</li>
<li>Delay notice email drafted with the cancel and refund option.</li>
<li>Refunds for canceled orders processed promptly.</li>
</ul>
<p><a class="sv-btn" href="APP_URL">Show a pre-order notice with Heedly</a></p>
<p><small>Sources: FTC, Business Guide to the Mail, Internet, or Telephone Order Merchandise Rule; 16 CFR Part 435.</small></p>""",
)

GUIDES["terms-checkbox-before-checkout"] = (
    "en",
    "\"I agree\" checkboxes before checkout: when they help and how to add one – Heedly",
    "Why US courts favor clickwrap agreements, what makes an online agreement checkbox effective, and how to require one for specific products before checkout.",
    "\"I agree\" checkboxes before checkout: when they help and how to add one",
    "← All guides",
    """<p>Many stores ask customers to tick "I agree" before buying custom work, rentals, age-sensitive items or products with special conditions. Done well, it gives you a clear record that the customer accepted the condition. Done badly, it adds friction and proves little. This guide explains the difference. It is general information, not legal advice.</p>
<h2>Why US courts care about the checkbox</h2>
<p>Courts generally enforce "clickwrap" agreements, where the customer must take an explicit action such as ticking a box that says "I agree". They are more reluctant with "browsewrap", where terms sit behind a link the customer never has to open.</p>
<p>In Berman v. Freedom Financial Network (9th Cir. 2022), the court restated a two-part test when the customer has no actual knowledge of the terms. First, the notice must be reasonably conspicuous. Second, the customer must take an action that unambiguously shows assent, and the customer must be told that the action means agreement. A button that only says "Continue" next to small grey text failed that test.</p>
<h2>What makes a checkbox effective</h2>
<ul>
<li><strong>Visible:</strong> next to the Add to cart or Checkout button, in readable size and contrast.</li>
<li><strong>Specific:</strong> it names the condition ("I understand this personalized item can't be returned"), not only "I agree to the terms".</li>
<li><strong>Unticked by default:</strong> the customer has to act.</li>
<li><strong>Required:</strong> the purchase cannot continue without it.</li>
<li><strong>Recorded:</strong> you can show later that this order was confirmed.</li>
</ul>
<h2>The Shopify checkout limitation</h2>
<p>On Shopify, custom checkout UI extensions for the information, shipping and payment steps are available only on Shopify Plus. Most stores therefore cannot add their own checkbox inside the checkout pages. The practical alternative is to ask before checkout, on the product page and in the cart, and then check at checkout that the confirmation was given.</p>
<h2>How Heedly handles it</h2>
<p>Heedly shows your notice on the product page and in the cart, on the products and collections you choose. On the Pro plan, the notice can require a confirmation: the customer ticks the box before Add to cart or checkout, and checkout validation blocks an order that reaches checkout without it, including through Buy it now. You can also limit the notice to visitors from specific countries.</p>
<p>Use it for product-specific conditions. Your general terms of service still belong on your policy pages.</p>
<h2>Wording examples</h2>
<blockquote><p>I understand this personalized item is made for me and can't be returned or exchanged.</p></blockquote>
<blockquote><p>I confirm I have checked the compatibility list for my device model.</p></blockquote>
<blockquote><p>I understand this item ships in 3 to 4 weeks.</p></blockquote>
<p><a class="sv-btn" href="APP_URL">Require a confirmation with Heedly</a></p>
<p><small>Sources: Berman v. Freedom Financial Network, LLC, 30 F.4th 849 (9th Cir. 2022); Shopify developer documentation, checkout UI extensions.</small></p>""",
)

_NEW_CARDS = """ <a class="sv-feature" href="/blogs/shopify-guides/final-sale-notice-online-store" lang="en"><h2>Final sale and no-returns notices for US stores</h2><p>California's posting rule, Shopify final sale items and wording examples.</p><span>Read guide →</span></a> <a class="sv-feature" href="/blogs/shopify-guides/pre-order-shipping-notice" lang="en"><h2>Pre-orders and the FTC 30-day rule</h2><p>How to state a ship date customers can rely on, and what to do when it slips.</p><span>Read guide →</span></a> <a class="sv-feature" href="/blogs/shopify-guides/terms-checkbox-before-checkout" lang="en"><h2>"I agree" checkboxes before checkout</h2><p>What makes a confirmation checkbox effective and how to add one on Shopify.</p><span>Read guide →</span></a>"""
_anchor = '<a class="sv-feature" href="/blogs/shopify-guides/prop-65-warning-online-store"'
_end = GUIDES_INDEX.index("</a>", GUIDES_INDEX.index(_anchor)) + len("</a>")
GUIDES_INDEX = GUIDES_INDEX[:_end] + _NEW_CARDS + GUIDES_INDEX[_end:]

# --- 2026-12-24: generator templates, cart drawer + compatibility guides, partners page ---
GENERATOR = GENERATOR.replace(
    '<option value="custom">Personalization</option>',
    '<option value="custom">Personalization</option><option value="preorder">Pre-order</option>'
    '<option value="madetoorder">Made to order</option><option value="finalsale">Final sale / no returns</option>',
).replace(
    "Create a clear product notice in English, French, German or Spanish.",
    "Create a clear product notice in English, French, German or Spanish: care, shipping, compatibility, personalization, pre-order, made-to-order or final sale.",
)
assert 'value="finalsale"' in GENERATOR

# Publication date shown on each guide (default: 2026-12-19).
GUIDE_DATES = {
    "prop-65-warning-online-store": "2026-12-21",
    "final-sale-notice-online-store": "2026-12-21",
    "pre-order-shipping-notice": "2026-12-21",
    "terms-checkbox-before-checkout": "2026-12-21",
    "cart-drawer-warnings": "2026-12-24",
    "product-compatibility-warnings": "2026-12-24",
}

GUIDES["cart-drawer-warnings"] = (
    "en",
    "Cart drawer warnings on Shopify: show a required notice in the slide-out cart – Heedly",
    "Why cart-page checkboxes miss the slide-out cart drawer on Shopify themes, and how to show a required product notice inside the drawer with Heedly.",
    "Cart drawer warnings: show a required notice in the slide-out cart",
    "← All guides",
    """<p>Many Shopify themes can open a slide-out cart drawer instead of sending shoppers to the cart page. That changes where a required notice has to appear: a checkbox that only lives on the cart page is never seen by customers who check out from the drawer.</p>
<h2>Why the drawer is a blind spot</h2>
<p>A cart page is a theme template, so app blocks can be added to it in the theme editor. A cart drawer is not a template. It is part of the theme's layout and is redrawn by the theme's own script whenever the cart changes. A block added to the cart page does not appear there.</p>
<p>The result is a gap. The shopper adds a made-to-order item from a collection page, the drawer opens, they press Checkout, and they never saw the condition you wanted them to confirm.</p>
<h2>What a drawer notice needs to do</h2>
<ul>
<li><strong>Appear next to the drawer's checkout button</strong>, only when the cart contains a product with a required notice.</li>
<li><strong>Survive cart updates.</strong> Themes redraw the drawer when quantities change, so the notice has to come back each time.</li>
<li><strong>Remember the answer.</strong> A confirmation ticked on the product page should already be ticked in the drawer.</li>
<li><strong>Never be the only barrier.</strong> Express buttons and direct checkout links can skip the drawer entirely, so the real check has to happen at checkout.</li>
</ul>
<h2>How Heedly handles the drawer</h2>
<p>Heedly's Pro plan includes a <em>Cart drawer confirmation</em> app embed. Once it is enabled, the required notices for the products in the cart are shown directly above the drawer's checkout button, and they are refreshed when the cart changes. It uses the same confirmation as the product page and the cart page, so a customer confirms once.</p>
<p>Checkout validation stays the final barrier: if an order reaches checkout without the confirmation, including through Buy it now, checkout asks the customer to go back and confirm.</p>
<h2>Set it up</h2>
<ol>
<li>Install <a href="APP_URL">Heedly: Product Warnings</a> and choose Pro.</li>
<li>Create an alert, choose its products and turn on <em>Require customers to confirm</em>.</li>
<li>In your Shopify admin, open Online Store &gt; Themes &gt; Customize &gt; App embeds and enable <em>Cart drawer confirmation</em>.</li>
<li>Add the alert product to the cart from a collection page and check the drawer.</li>
</ol>
<h2>Test before you rely on it</h2>
<ul>
<li>Add the product, open the drawer: the notice and checkbox are visible above Checkout.</li>
<li>Change the quantity: the notice is still there.</li>
<li>Remove the product: the notice disappears.</li>
<li>Try to check out without ticking: checkout asks for the confirmation.</li>
<li>Tick the box and check out: the order goes through.</li>
</ul>
<p>The drawer embed is built for themes that follow Shopify's standard drawer structure, such as Dawn and Horizon. Heavily customized drawers and third-party cart apps may behave differently, which is another reason checkout validation matters. If your theme's drawer does not show the notice, <a href="/pages/contact">contact us</a> with your theme name.</p>
<p><a class="sv-btn" href="APP_URL">Add drawer confirmation with Heedly</a></p>""",
)

GUIDES["product-compatibility-warnings"] = (
    "en",
    "Product compatibility warnings: reduce wrong-fit orders in your online store – Heedly",
    "How to write and place a compatibility warning for parts, accessories and electronics, with wording examples and a way to make customers confirm fitment on Shopify.",
    "Product compatibility warnings: how to reduce wrong-fit orders",
    "← All guides",
    """<p>Car parts, phone cases, printer cartridges, chargers, replacement filters: when a product only works with specific models, wrong-fit orders become returns, refunds and bad reviews. A clear compatibility warning, shown at the right moment, helps customers catch the mistake before they pay.</p>
<h2>Why the product description is not enough</h2>
<p>Compatibility details usually sit in a long description or a specification table. A shopper who looks only at the photo and the price can miss them. The information was on the page, but not where the decision was made.</p>
<h2>What a good compatibility warning says</h2>
<ul>
<li><strong>What to check:</strong> the model number, the year, the connector type or the dimension that matters.</li>
<li><strong>Where to find it:</strong> "the model number is on the label under the device".</li>
<li><strong>What happens if it is wrong:</strong> your real return or exchange terms for wrong-fit orders.</li>
</ul>
<h2>Wording examples</h2>
<blockquote><p>Check before you order: this part fits 2019 to 2023 models only. Your model year is on the sticker inside the driver's door.</p></blockquote>
<blockquote><p>Compatible with USB-C devices only. It does not fit Lightning or Micro-USB ports.</p></blockquote>
<blockquote><p>Measure first: this cover fits tables up to 180 cm long. See the size guide below.</p></blockquote>
<p>Keep one fact per notice. If a product has three constraints, lead with the one that causes the most returns. The <a href="/pages/product-warning-generator">free warning generator</a> includes a compatibility template you can edit.</p>
<h2>Target the warning, don't show it everywhere</h2>
<p>A warning that appears on every product is quickly ignored. Show each compatibility notice only on the products it applies to: a collection ("2019 to 2023 parts"), a tag ("usb-c") or a vendor. In Heedly you pick the products, collections, tags or vendors for each alert, on the free plan too.</p>
<h2>Ask for confirmation on high-return items</h2>
<p>For expensive parts or items you cannot resell after opening, ask the customer to confirm the check: "I confirm I have checked my model number." On Heedly's Pro plan the customer ticks this before checkout, and checkout blocks orders that reach it without the tick. A reference to the confirmed alert travels with the order.</p>
<p>A confirmation does not replace your legal return obligations. It makes sure the customer saw the information.</p>
<h2>Checklist</h2>
<ul>
<li>One clear compatibility fact per product group.</li>
<li>Notice placed next to the Add to cart button.</li>
<li>Notice repeated in the cart.</li>
<li>Confirmation required on high-return or non-resellable items.</li>
<li>Wrong-fit return terms stated on your policy page.</li>
</ul>
<p><a class="sv-btn" href="APP_URL">Add compatibility warnings with Heedly</a></p>""",
)

_CARDS_1224 = """ <a class="sv-feature" href="/blogs/shopify-guides/cart-drawer-warnings" lang="en"><h2>Cart drawer warnings on Shopify</h2><p>Why cart-page checkboxes miss the slide-out drawer, and how to show a required notice inside it.</p><span>Read guide →</span></a> <a class="sv-feature" href="/blogs/shopify-guides/product-compatibility-warnings" lang="en"><h2>Product compatibility warnings</h2><p>Reduce wrong-fit orders for parts, accessories and electronics with a clear, targeted notice.</p><span>Read guide →</span></a>"""
_a = '<a class="sv-feature" href="/blogs/shopify-guides/terms-checkbox-before-checkout"'
_e = GUIDES_INDEX.index("</a>", GUIDES_INDEX.index(_a)) + len("</a>")
GUIDES_INDEX = GUIDES_INDEX[:_e] + _CARDS_1224 + GUIDES_INDEX[_e:]

PARTNERS_META = {
    "title": "Heedly for Shopify agencies, developers and freelancers",
    "description": "Use Heedly on client stores to show product notices and require customer confirmation before checkout, without custom theme code. Setup notes for Shopify partners.",
}
PARTNERS = """<section class="sv-region sv-block" lang="en"><div class="sv-wrap"> <div class="sv-heading"><h1>Heedly for Shopify agencies and developers</h1><p>When a client asks for "a warning on these products" or "a checkbox customers must tick before buying", you can set it up in minutes instead of writing and maintaining theme code.</p><div class="sv-actions"><a class="sv-btn" href="APP_URL">View Heedly on the Shopify App Store <span aria-hidden="true">↗</span></a><a class="sv-btn sv-secondary" href="mailto:SUPPORT_EMAIL?subject=Heedly%20partner%20question">Email us</a></div></div>
<div class="sv-feature-grid"> <article class="sv-feature"><h2>The requests it covers</h2><p>Final sale and no-returns notices, made-to-order lead times, pre-order ship dates, compatibility checks, care and safety information, California Prop 65 text, country-specific notices.</p></article> <article class="sv-feature"><h2>No theme code to maintain</h2><p>Notices are app blocks for the product page and cart page, plus an app embed for the cart drawer. They are added and moved in the theme editor, like any other block.</p></article> <article class="sv-feature"><h2>Enforced at checkout</h2><p>On Pro, a required confirmation is checked by Shopify checkout validation, including Buy it now. It does not depend on Shopify Plus checkout extensions.</p></article> <article class="sv-feature"><h2>Built for multilingual stores</h2><p>Each notice can be translated, with right-to-left support for Arabic and Hebrew storefronts. The admin is available in English, French, Spanish and German.</p></article> <article class="sv-feature"><h2>Free plan for simple cases</h2><p>Informational notices with product, collection, tag and vendor targeting are free. Pro ($4.99/month) adds required confirmation and visitor country targeting.</p></article> <article class="sv-feature"><h2>Test on development stores</h2><p>Shopify does not bill app subscriptions on eligible development stores, so you can build and test the full Pro flow before the client's store goes live.</p></article> </div>
<div class="sv-guide-reading"><div class="sv-guide-content"> <h2>Typical setup on a client store</h2> <ol> <li>Install Heedly from the Shopify App Store.</li> <li>Create one alert per rule. The <a href="/pages/product-warning-generator">free generator</a> gives you a starting text for final sale, made to order, pre-order, compatibility and care.</li> <li>Choose where each alert shows: products, collections, tags or vendors.</li> <li>In the theme editor, add the Product alert block to the product page and the Cart confirmation block to the cart page. If the theme uses a cart drawer, enable the Cart drawer confirmation embed under App embeds.</li> <li>On Pro, turn on required confirmation and test checkout, including Buy it now.</li> </ol> <h2>What Heedly does not do</h2> <p>Heedly displays the merchant's notices and, on Pro, asks the customer to confirm them before checkout. It does not write legal text for the merchant and it does not guarantee legal compliance or prevent disputes. The merchant remains responsible for the accuracy of each notice.</p> <h2>Questions, edge cases, theme issues</h2> <p>If a client's theme behaves differently, or you need something Heedly doesn't do yet, write to <a href="mailto:SUPPORT_EMAIL?subject=Heedly%20partner%20question">SUPPORT_EMAIL</a>. Replies come from the developer. Useful resources for client handover: the <a href="/blogs/shopify-guides/add-product-warnings-shopify">setup guide</a>, the <a href="/blogs/shopify-guides/cart-drawer-warnings">cart drawer guide</a> and the <a href="/pages/product-warning-generator">free notice generator</a>.</p> </div></div>
</div></section>"""

# Home: FAQ data reused for structured data.
HOME_FAQ = [
    ("Can I start without paying?", "Yes. The Free plan includes informational alerts on product pages, targeting and translations. Pro adds mandatory checkout acknowledgement and visitor country targeting."),
    ("Where does the confirmation appear?", "On supported product and full cart pages with the app blocks enabled. On compatible themes, Pro can also show it in the sliding cart drawer when the Cart drawer confirmation app embed is enabled. Pro also validates acknowledgement at checkout."),
    ("Does Heedly guarantee legal compliance?", "No. Heedly helps communicate merchant-provided notices. You are responsible for the accuracy and suitability of your warnings."),
    ("How do I install it?", "Open Heedly: Product Warnings in the Shopify App Store, install it, and follow the setup instructions to enable the theme app blocks."),
]
for _q, _a2 in HOME_FAQ:
    assert _q in HOME and _a2 in HOME, _q

# --- 2026-12-24: the cart only shows alerts that require confirmation (Pro).
# Informational notices appear on the product page. Keep every page accurate.
def _fix(text, old, new):
    assert text.count(old) == 1, (text.count(old), old)
    return text.replace(old, new)


HOME = _fix(HOME, "Add important notices on product pages and the cart page.",
            "Add important notices on product pages. Pro repeats required confirmations in the cart.")
HOME_META = dict(HOME_META, description="Add targeted product warnings in Shopify with Heedly and ask customers to confirm them before checkout. Free warning generator and demo. Free plan available.")
GENERATOR = _fix(GENERATOR, "Heedly displays targeted product and cart warnings. Its free plan",
                 "Heedly displays targeted warnings on product pages. Its free plan")
PARTNERS = _fix(PARTNERS, "Notices are app blocks for the product page and cart page, plus an app embed for the cart drawer.",
                "Notices are an app block on the product page. On Pro, required confirmations also appear in the cart page and, through an app embed, in the cart drawer.")
PARTNERS = _fix(PARTNERS, "add the Product alert block to the product page and the Cart confirmation block to the cart page. If the theme",
                "add the Product alert block to the product page. On Pro, also add the Cart confirmation block to the cart page. If the theme")
_BODY_FIXES = {
    "product-warning-examples-shopify": [("display notices on supported product and full cart pages", "display notices on supported product pages")],
    "final-sale-notice-online-store": [("Heedly shows the notice on the product page and in the cart on the products you choose, and on the Pro plan it can require the customer to confirm it before checkout.",
                                        "Heedly shows the notice on the page of the products you choose. On the Pro plan it can require the customer to confirm it before checkout, and it then repeats the notice in the cart.")],
    "pre-order-shipping-notice": [("Heedly can show the ship-date notice on the product page and in the cart, and on the Pro plan require the customer to tick a confirmation before checkout.",
                                   "Heedly can show the ship-date notice on the product page. On the Pro plan it can require the customer to tick a confirmation before checkout, and it then repeats the notice in the cart.")],
    "terms-checkbox-before-checkout": [("Heedly shows your notice on the product page and in the cart, on the products and collections you choose.",
                                        "Heedly shows your notice on the page of the products and collections you choose.")],
}
for _slug, _pairs in _BODY_FIXES.items():
    _g = list(GUIDES[_slug])
    for _old, _new in _pairs:
        _g[5] = _fix(_g[5], _old, _new)
    GUIDES[_slug] = tuple(_g)
_g = list(GUIDES["prop-65-warning-online-store"])
import re as _re
_m = _re.search(r", and the cart block if you also want it in the cart", _g[5])
assert _m
_g[5] = _g[5].replace(_m.group(0), "", 1)
GUIDES["prop-65-warning-online-store"] = tuple(_g)

# --- 2026-12-24: checkbox bypass guide, and the tutorial video on the home page.
GUIDES["buy-it-now-skips-checkbox-shopify"] = (
    "en",
    "Buy it now skips your Shopify terms checkbox: why, and how to fix it – Heedly",
    "Cart-page checkboxes miss Buy it now, express buttons and direct cart links on Shopify. See which paths skip them, how to test your store and three ways to fix it.",
    "Why customers can skip your Shopify checkbox with Buy it now, and how to fix it",
    "← All guides",
    """<p>You added an "I agree" checkbox to the cart, and orders still arrive from customers who never ticked it. Usually the checkbox works. The customer just took a path that never shows it.</p>
<h2>Which paths skip a cart checkbox</h2>
<table>
<thead><tr><th scope="col">How the customer buys</th><th scope="col">Sees a cart-page checkbox?</th></tr></thead>
<tbody>
<tr><td>Add to cart, then the cart page</td><td>Yes</td></tr>
<tr><td>Cart drawer, then Checkout</td><td>Only if the drawer has its own checkbox</td></tr>
<tr><td>Buy it now</td><td>No, it goes straight to checkout</td></tr>
<tr><td>Express button on the product page (Shop Pay, PayPal, Apple Pay, Google Pay)</td><td>No</td></tr>
<tr><td>Direct cart link from an email or an ad</td><td>No, it opens checkout by default</td></tr>
</tbody>
</table>
<p>Shopify's own help page says these buttons do not support cart attributes, the fields a cart checkbox normally uses.</p>
<h2>Test your store in five minutes</h2>
<ol>
<li>Open a product that needs the confirmation, in a private window.</li>
<li>Press <em>Buy it now</em> without ticking anything. If you reach the payment step with no message, the checkbox can be skipped.</li>
<li>Repeat from the cart drawer.</li>
<li>Add the product, tick the box, untick it, then go to checkout. The order should be stopped.</li>
<li>On your phone, repeat with each express button you offer.</li>
</ol>
<h2>Three ways to fix it</h2>
<h3>1. Hide the fast buttons on those products</h3>
<p>Free, and quick in most themes. In the theme editor, open the product template, select <em>Buy buttons</em> and turn off the dynamic (accelerated) checkout buttons. Use a separate product template so your other products keep them. This does not close direct cart links, and you lose the faster checkout on those products.</p>
<h3>2. Put the checkbox on the product page</h3>
<p>The customer sees the condition before choosing any button. If it only disables <em>Add to cart</em> in the browser, though, other paths stay open, so test all of them.</p>
<h3>3. Check the confirmation at checkout</h3>
<p>Shopify has server-side cart and checkout validation. A rule stops the order when a condition is not met, whichever button was used. Shopify's documentation says it includes express checkouts, and stores on any plan can use it through an App Store app. This is the only one of the three that does not depend on the path the customer took. One limit: if the check itself fails to run, Shopify lets the order through unless the app chose otherwise.</p>
<h2>How Heedly does it</h2>
<p>On the Pro plan, Heedly combines 2 and 3. The notice and its checkbox appear on the products you choose, in the cart and in supported cart drawers. Checkout validation then blocks an order that arrives without the confirmation, including with Buy it now. <a href="https://youtu.be/xGJmBxxGzAI">Watch the 90-second tutorial</a>.</p>
<p>We test Buy it now ourselves. Express wallets depend on your payment settings and the customer's device, so try the ones you offer before you rely on them.</p>
<p>A ticked box shows that the customer accepted the notice. It does not prove they read it, and it does not replace legal advice on your terms.</p>
<p><a class="sv-btn" href="APP_URL">Require a confirmation with Heedly</a></p>
<p><small>Checked December 24, 2026. Sources: Shopify Help Center, <a href="https://help.shopify.com/en/manual/online-store/dynamic-checkout/compatibility">Accelerated checkout buttons compatibility</a> and <a href="https://help.shopify.com/en/manual/checkout-settings/cart-permalink">Cart permalinks</a>; Shopify developer documentation, <a href="https://shopify.dev/docs/api/functions/2026-01/cart-and-checkout-validation">Cart and Checkout Validation Function API</a> and <a href="https://shopify.dev/changelog/cart-and-checkout-validation-function-api">availability on any plan</a>.</small></p>""",
)
GUIDE_DATES["buy-it-now-skips-checkbox-shopify"] = "2026-12-24"
_card = """<a class="sv-feature" href="/blogs/shopify-guides/buy-it-now-skips-checkbox-shopify" lang="en"><h2>Buy it now skips your checkbox</h2><p>Which purchase paths miss a cart checkbox on Shopify, how to test yours, and three ways to fix it.</p><span>Read guide →</span></a> """
GUIDES_INDEX = GUIDES_INDEX.replace(_a, _card + _a, 1)

# The tutorial shows the real app, so link it from the hero.
HOME = _fix(HOME, "Free plan available. Pro adds mandatory confirmation.</p>",
            'Free plan available. Pro adds mandatory confirmation. <a href="https://youtu.be/xGJmBxxGzAI">Watch the 90-second tutorial</a></p>')

# --- 2026-12-24: custom products and the EU right of withdrawal (EN + FR).
GUIDES["custom-products-eu-withdrawal-notice"] = (
    "en",
    "Custom products and the EU right of withdrawal: what to tell customers – Heedly",
    "Personalised goods are exempt from the EU 14-day right of withdrawal, but customers must be told before they order. What qualifies, where to say it and wording examples.",
    "Custom products and the EU right of withdrawal: what to say before the order",
    "\u2190 All guides",
    """<p>If you sell online to consumers in the EU, they can normally change their mind within 14 days. Personalised products are an exception, with a condition many stores miss: you have to tell the customer <strong>before</strong> they order. This guide is general information, not legal advice. National rules add detail, so check the countries you sell to.</p>
<h2>What the rule says</h2>
<p>Directive 2011/83/EU lists the exceptions in Article 16. Three matter most for online stores:</p>
<ul>
<li>goods made to the customer's specifications or clearly personalised;</li>
<li>goods that spoil or expire quickly;</li>
<li>sealed goods that cannot be returned for health or hygiene reasons, once opened.</li>
</ul>
<p>Article 6 adds the condition. When there is no right of withdrawal, the seller must say so before the customer is bound by the order. It is also up to the seller to prove that this information was given.</p>
<h2>Made to order is not the same as personalised</h2>
<p>Producing an item after the order does not make it personalised. What counts is that it is made to this customer's own specifications.</p>
<table>
<thead><tr><th scope="col">Product</th><th scope="col">Exception?</th></tr></thead>
<tbody>
<tr><td>Ring engraved with the customer's text</td><td>Likely</td></tr>
<tr><td>Curtains cut to the customer's measurements</td><td>Likely</td></tr>
<tr><td>Standard mug that you produce after the order</td><td>Unlikely</td></tr>
<tr><td>Sofa in one of your five standard colours</td><td>Not in France, says its public service site. Elsewhere, get advice</td></tr>
</tbody>
</table>
<p>If the exception does not apply, a notice saying "no returns" does not remove the customer's right. It may also be misleading.</p>
<p>When the exception does apply, it does not depend on whether you have started production. The EU Court of Justice decided this in case C-529/19 (M\u00f6bel Kraft, 2020), about a fitted kitchen.</p>
<h2>Where to say it</h2>
<ul>
<li><strong>On the product page,</strong> next to the personalisation fields or the Add to cart button.</li>
<li><strong>In your terms and return policy,</strong> with the same words.</li>
<li><strong>Only on the products concerned.</strong> A store-wide "no returns" notice is wrong for your standard products.</li>
</ul>
<h2>Wording examples</h2>
<blockquote><p>Made with your text. Because this item is personalised, the 14-day right of withdrawal does not apply. Your rights if it is faulty stay the same.</p></blockquote>
<blockquote><p>Cut to your measurements. Please check them: this item cannot be returned if you change your mind.</p></blockquote>
<p>The rule asks for information, not for a tick. A required confirmation is your choice: it adds a step, but it makes the notice hard to miss on expensive custom work.</p>
<h2>How to show it on Shopify</h2>
<p>You can write the notice in each product description, for free. With Heedly you write it once and show it only on the products, collections or tags you choose, in several languages. The Free plan covers this. On Pro, customers must also tick a confirmation before checkout.</p>
<h2>Checklist</h2>
<ul>
<li>The product is really made to the customer's specifications.</li>
<li>The notice is visible before Add to cart, without opening a tab.</li>
<li>It is translated for each language you sell in.</li>
<li>Standard products keep the normal 14-day information.</li>
<li>Nothing suggests that faulty items cannot be returned.</li>
</ul>
<p><a class="sv-btn" href="APP_URL">Show the notice with Heedly</a></p>
<p><small>Checked December 24, 2026. Sources: Directive 2011/83/EU, <a href="https://www.legislation.gov.uk/eudr/2011/83/chapter/III/2011-10-25/data.htm">Articles 6 and 16</a>; European Consumer Centre Netherlands, <a href="https://www.eccnederland.nl/en/news/cooling-period-customised-products">Cooling-off period for customised products</a> (case C-529/19); Service-Public (France), <a href="https://www.service-public.gouv.fr/particuliers/vosdroits/F10485">right of withdrawal</a>. The rest of the table is our reading of the rule, not an official list.</small></p>""",
)
GUIDES["produit-personnalise-droit-retractation"] = (
    "fr",
    "Produit personnalis\u00e9 et droit de r\u00e9tractation : que dire au client ? \u2013 Heedly",
    "Un produit personnalis\u00e9 \u00e9chappe au droit de r\u00e9tractation de 14 jours, \u00e0 condition d'en informer le client avant la commande. Cas concern\u00e9s, emplacement et exemples.",
    "Produit personnalis\u00e9 et droit de r\u00e9tractation : que dire avant la commande ?",
    "\u2190 Tous les guides",
    """<p>Un consommateur qui ach\u00e8te en ligne dispose en principe de 14 jours pour changer d'avis. Les produits personnalis\u00e9s font exception, \u00e0 une condition souvent oubli\u00e9e : le client doit en \u00eatre inform\u00e9 <strong>avant</strong> de commander. Ce guide donne des informations g\u00e9n\u00e9rales et ne remplace pas un avis juridique.</p>
<h2>Ce que dit la r\u00e8gle</h2>
<p>En France, l'article L.221-28 du Code de la consommation dresse la liste des exceptions. Trois concernent souvent les boutiques en ligne :</p>
<ul>
<li>les biens confectionn\u00e9s selon les sp\u00e9cifications du consommateur ou nettement personnalis\u00e9s ;</li>
<li>les biens qui se d\u00e9t\u00e9riorent ou se p\u00e9riment rapidement ;</li>
<li>les biens descell\u00e9s apr\u00e8s la livraison, qui ne peuvent \u00eatre renvoy\u00e9s pour des raisons d'hygi\u00e8ne ou de protection de la sant\u00e9.</li>
</ul>
<p>Quand le droit de r\u00e9tractation ne s'applique pas, le vendeur doit l'indiquer avant la commande. La directive europ\u00e9enne 2011/83/UE pr\u00e9cise aussi que c'est \u00e0 lui de prouver qu'il a donn\u00e9 cette information.</p>
<h2>Fabriqu\u00e9 sur commande ne veut pas dire personnalis\u00e9</h2>
<p>Fabriquer un article apr\u00e8s la commande ne suffit pas. Il doit \u00eatre r\u00e9alis\u00e9 selon les sp\u00e9cifications de ce client.</p>
<table>
<thead><tr><th scope="col">Produit</th><th scope="col">Exception ?</th></tr></thead>
<tbody>
<tr><td>Bague grav\u00e9e avec le texte du client</td><td>Probable</td></tr>
<tr><td>Rideaux coup\u00e9s aux mesures du client</td><td>Probable</td></tr>
<tr><td>Tasse standard produite apr\u00e8s la commande</td><td>Peu probable</td></tr>
<tr><td>Canap\u00e9 dans l'une de vos cinq couleurs standard</td><td>Non : choisir dans une gamme standard ne suffit pas, selon Service-Public</td></tr>
</tbody>
</table>
<p>Si l'exception ne s'applique pas, \u00e9crire \u00ab ni repris ni \u00e9chang\u00e9 \u00bb ne supprime pas le droit du client. La mention peut m\u00eame l'induire en erreur.</p>
<p>Si elle s'applique, peu importe que la fabrication ait commenc\u00e9 ou non. La Cour de justice de l'Union europ\u00e9enne l'a jug\u00e9 en 2020 dans l'affaire C-529/19 (M\u00f6bel Kraft), \u00e0 propos d'une cuisine \u00e9quip\u00e9e.</p>
<h2>O\u00f9 l'indiquer</h2>
<ul>
<li><strong>Sur la page produit,</strong> pr\u00e8s des champs de personnalisation ou du bouton d'ajout au panier.</li>
<li><strong>Dans vos CGV et votre politique de retour,</strong> avec les m\u00eames mots.</li>
<li><strong>Seulement sur les produits concern\u00e9s.</strong> Une mention \u00ab aucun retour \u00bb sur toute la boutique est fausse pour vos produits standard.</li>
</ul>
<h2>Exemples de texte</h2>
<blockquote><p>R\u00e9alis\u00e9 avec votre texte. Cet article \u00e9tant personnalis\u00e9, le droit de r\u00e9tractation de 14 jours ne s'applique pas. Vos garanties l\u00e9gales restent les m\u00eames.</p></blockquote>
<blockquote><p>Coup\u00e9 \u00e0 vos mesures. V\u00e9rifiez-les bien : cet article ne peut pas \u00eatre retourn\u00e9 si vous changez d'avis.</p></blockquote>
<p>La r\u00e8gle impose d'informer, pas de faire cocher une case. Une confirmation obligatoire reste votre choix : elle ajoute une \u00e9tape, mais le client ne peut plus manquer l'information sur un article sur mesure co\u00fbteux.</p>
<h2>L'afficher sur Shopify</h2>
<p>Vous pouvez \u00e9crire cette mention gratuitement dans chaque description. Avec Heedly, vous l'\u00e9crivez une fois et ne l'affichez que sur les produits, collections ou tags choisis, en plusieurs langues. Le plan Free suffit. Avec Pro, le client doit en plus cocher une confirmation avant le paiement.</p>
<h2>\u00c0 v\u00e9rifier</h2>
<ul>
<li>Le produit est vraiment r\u00e9alis\u00e9 selon les sp\u00e9cifications du client.</li>
<li>La mention est visible avant l'ajout au panier, sans ouvrir d'onglet.</li>
<li>Elle est traduite dans chaque langue de vente.</li>
<li>Les produits standard gardent l'information normale sur les 14 jours.</li>
<li>Rien ne laisse croire qu'un article d\u00e9fectueux ne peut pas \u00eatre retourn\u00e9.</li>
</ul>
<p><a class="sv-btn" href="APP_URL">Afficher la mention avec Heedly</a></p>
<p><small>V\u00e9rifi\u00e9 le 24 d\u00e9cembre 2026. Sources : Service-Public, <a href="https://www.service-public.gouv.fr/particuliers/vosdroits/F10485">droit de r\u00e9tractation du consommateur</a> ; directive 2011/83/UE, <a href="https://www.legislation.gov.uk/eudr/2011/83/chapter/III/2011-10-25/data.htm">articles 6 et 16</a> ; Centre europ\u00e9en des consommateurs des Pays-Bas, <a href="https://www.eccnederland.nl/en/news/cooling-period-customised-products">affaire C-529/19</a>. Le reste du tableau est notre lecture de la r\u00e8gle, pas une liste officielle.</small></p>""",
)
GUIDE_DATES["custom-products-eu-withdrawal-notice"] = "2026-12-24"
GUIDE_DATES["produit-personnalise-droit-retractation"] = "2026-12-24"
HREFLANG_GROUPS = [HREFLANG_GROUP, {"en": "custom-products-eu-withdrawal-notice", "fr": "produit-personnalise-droit-retractation"}]
_cards_eu = """<a class="sv-feature" href="/blogs/shopify-guides/custom-products-eu-withdrawal-notice" lang="en"><h2>Custom products and the EU right of withdrawal</h2><p>What counts as personalised, and what to tell customers before they order.</p><span>Read guide \u2192</span></a> <a class="sv-feature" href="/blogs/shopify-guides/produit-personnalise-droit-retractation" lang="fr"><h2>Produit personnalis\u00e9 et droit de r\u00e9tractation</h2><p>Les cas concern\u00e9s, et ce qu'il faut dire au client avant la commande.</p><span>Lire le guide \u2192</span></a> """
GUIDES_INDEX = GUIDES_INDEX.replace(_a, _cards_eu + _a, 1)

# --- 2026-12-24: consent record (extension version 11, Pro).
# Say what it is: a record kept with the order. Never a proof or a legal guarantee.
HOME = _fix(HOME, "<p>Pro can require customers to confirm a notice before completing checkout.</p>",
            "<p>Pro can require customers to confirm a notice before completing checkout. The text they accepted and the time are saved with the order.</p>")
HOME = _fix(HOME, "<li>Confirmation in the cart page and cart drawer</li>",
            "<li>Confirmation in the cart page and cart drawer</li><li>Accepted text and time saved with the order</li>")
HOME = _fix(HOME, '<tr><th scope="row">Visitor country targeting</th>',
            '<tr><th scope="row">Accepted text and time saved with the order</th><td><span class="sv-no">No</span></td><td>Yes</td></tr><tr><th scope="row">Visitor country targeting</th>')
_q_record = "Can I see later what a customer accepted?"
_a_record = ("Yes, on Pro. The order page in your Shopify admin shows the notice text the customer accepted and the time, in UTC. "
             "Look under Additional details, or under the product for Buy it now. It is a record kept with the order, not a legal guarantee.")
HOME = _fix(HOME, "<details><summary>Does Heedly guarantee legal compliance?</summary>",
            "<details><summary>%s</summary><p>%s</p></details><details><summary>Does Heedly guarantee legal compliance?</summary>" % (_q_record, _a_record))
HOME_FAQ.insert(2, (_q_record, _a_record))
PARTNERS = _fix(PARTNERS, "including Buy it now. It does not depend on Shopify Plus checkout extensions.</p>",
                "including Buy it now. It does not depend on Shopify Plus checkout extensions. The accepted text and time are saved with the order.</p>")

_RECORD_FIXES = {
    "require-customer-acknowledgement-shopify": [(
        "Verify the resulting test order in Shopify admin for the positive case.",
        "Verify the resulting test order in Shopify admin for the positive case: it should show the text you accepted and the time, under Additional details or under the product for Buy it now.")],
    "terms-checkbox-before-checkout": [(
        "<p>Use it for product-specific conditions. Your general terms of service",
        "<p>The order then keeps the exact text the customer accepted, in their language, and the time. You see it on the order page in your Shopify admin, under Additional details, or under the product for Buy it now. "
        "If you change the notice later, past orders keep the text shown at the time. It contains no IP address or device details, and it shows that the box was ticked, not that the text was read.</p>\n"
        "<p>Use it for product-specific conditions. Your general terms of service")],
    "product-compatibility-warnings": [(
        "A reference to the confirmed alert travels with the order.",
        "The text they accepted and the time are saved with the order.")],
    "buy-it-now-skips-checkbox-shopify": [(
        "blocks an order that arrives without the confirmation, including with Buy it now. <a",
        "blocks an order that arrives without the confirmation, including with Buy it now. The accepted text and the time are saved with the order. <a")],
    "custom-products-eu-withdrawal-notice": [(
        "On Pro, customers must also tick a confirmation before checkout.</p>",
        "On Pro, customers must also tick a confirmation before checkout, and the text they accepted is saved with the order, with the time.</p>")],
    "produit-personnalise-droit-retractation": [(
        "Avec Pro, le client doit en plus cocher une confirmation avant le paiement.</p>",
        "Avec Pro, le client doit en plus cocher une confirmation avant le paiement. Le texte accept\u00e9 et l'heure sont enregistr\u00e9s avec la commande.</p>")],
}
for _slug, _pairs in _RECORD_FIXES.items():
    _g = GUIDES[_slug]
    _body = _g[5]
    for _old, _new in _pairs:
        _body = _fix(_body, _old, _new)
    GUIDES[_slug] = _g[:5] + (_body,) + tuple(_g[6:])
    GUIDE_DATES[_slug] = "2026-12-24"
