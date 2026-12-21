# Heedly website

Static marketing site for [Heedly: Product Warnings](https://apps.shopify.com/heedly-product-warnings),
served by GitHub Pages from `docs/`.

Edit `src/content.py` (texts) or `assets/` (styles, scripts), then run:

```
python3 src/build.py
```

and commit the regenerated `docs/` folder. If a custom domain is added, change
`SITE_URL` in `src/build.py` and rebuild.
