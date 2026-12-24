// Free product warning generator. Everything runs in the browser; nothing is sent to a server.
(() => {
  "use strict";
  const templates = {
    "en": {
      "title": "Important information",
      "care": "Please follow the care instructions provided with this product.",
      "shipping": "Please check the stated dispatch and delivery estimates before ordering.",
      "compat": "Please verify the dimensions and compatibility with your equipment before ordering.",
      "custom": "Please review your personalization details before placing your order.",
      "label": "Product: ",
      "preorder": "This is a pre-order item. Please check the estimated ship date shown on this page before ordering.",
      "madetoorder": "This item is made to order. Production starts after your order is placed, so please check the stated production time before ordering.",
      "finalsale": "This item is final sale. It cannot be returned or exchanged, except where the law gives you that right or the item arrives damaged or defective."
    },
    "fr": {
      "title": "Information importante",
      "care": "Veuillez respecter les consignes d’entretien fournies avec ce produit.",
      "shipping": "Veuillez vérifier les délais d’expédition et de livraison indiqués avant de commander.",
      "compat": "Veuillez vérifier les dimensions et la compatibilité avec votre équipement avant de commander.",
      "custom": "Veuillez vérifier vos informations de personnalisation avant de passer commande.",
      "label": "Produit : ",
      "preorder": "Cet article est en précommande. Veuillez vérifier la date d’expédition estimée indiquée sur cette page avant de commander.",
      "madetoorder": "Cet article est fabriqué à la commande. La fabrication commence après votre commande : veuillez vérifier le délai de fabrication indiqué avant de commander.",
      "finalsale": "Cet article est en vente finale. Il ne peut être ni repris ni échangé, sauf lorsque la loi vous accorde ce droit ou si l’article arrive endommagé ou défectueux."
    },
    "de": {
      "title": "Wichtige Information",
      "care": "Bitte beachten Sie die mitgelieferten Pflegehinweise für dieses Produkt.",
      "shipping": "Bitte prüfen Sie vor der Bestellung die angegebenen Versand- und Lieferzeiten.",
      "compat": "Bitte prüfen Sie vor der Bestellung die Maße und die Kompatibilität mit Ihrer Ausstattung.",
      "custom": "Bitte prüfen Sie Ihre Personalisierungsangaben vor der Bestellung.",
      "label": "Produkt: ",
      "preorder": "Dieser Artikel ist eine Vorbestellung. Bitte prüfen Sie vor der Bestellung das auf dieser Seite angegebene voraussichtliche Versanddatum.",
      "madetoorder": "Dieser Artikel wird auf Bestellung gefertigt. Die Fertigung beginnt nach Ihrer Bestellung. Bitte prüfen Sie vor der Bestellung die angegebene Fertigungszeit.",
      "finalsale": "Dieser Artikel ist vom Umtausch ausgeschlossen. Eine Rückgabe oder ein Umtausch ist nicht möglich, außer wenn Ihnen ein gesetzliches Recht zusteht oder der Artikel beschädigt oder mangelhaft ankommt."
    },
    "es": {
      "title": "Información importante",
      "care": "Sigue las instrucciones de cuidado que acompañan a este producto.",
      "shipping": "Comprueba los plazos de envío y entrega indicados antes de realizar el pedido.",
      "compat": "Comprueba las dimensiones y la compatibilidad con tu equipo antes de realizar el pedido.",
      "custom": "Revisa los datos de personalización antes de realizar el pedido.",
      "label": "Producto: ",
      "preorder": "Este artículo está en preventa. Comprueba la fecha de envío estimada que se indica en esta página antes de realizar el pedido.",
      "madetoorder": "Este artículo se fabrica bajo pedido. La fabricación comienza después de tu pedido, así que comprueba el plazo de fabricación indicado antes de comprar.",
      "finalsale": "Este artículo es de venta final. No admite devoluciones ni cambios, salvo cuando la ley te reconozca ese derecho o el artículo llegue dañado o defectuoso."
    }
  };

  const setup = (root) => {
    if (root.dataset.svReady === "true") return;
    root.dataset.svReady = "true";
    const form = root.querySelector("[data-sv-form]");
    const out = root.querySelector("[data-sv-output]");
    const status = root.querySelector("[data-sv-status]");

    function generate() {
      const data = new FormData(form);
      const lang = String(data.get("language"));
      const t = templates[lang] || templates.en;
      const product = String(data.get("product") || "").trim();
      const note = String(data.get("note") || "").trim();
      out.lang = lang;
      out.value = [t.title, product ? t.label + product : "", t[String(data.get("category"))] || t.care, note]
        .filter(Boolean)
        .join("\n\n");
      status.textContent = "Draft generated. Review and edit before copying.";
    }

    form.addEventListener("submit", (e) => { e.preventDefault(); generate(); });
    root.querySelector("[data-sv-copy]").addEventListener("click", async () => {
      try {
        if (!navigator.clipboard) throw Error();
        await navigator.clipboard.writeText(out.value);
        status.textContent = "Notice copied.";
      } catch {
        out.focus();
        out.select();
        status.textContent = "Text selected. Use Ctrl+C or your device's Copy command.";
      }
    });
  };

  document.querySelectorAll("[data-sv-generator]").forEach(setup);
})();
