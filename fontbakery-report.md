## FontBakery report

fontbakery version: 1.1.0







## Check results



<details><summary>[28] CSUAvvaShenouda-Regular.ttf</summary>
<div>
<details>
    <summary>💥 <b>ERROR</b> Check METADATA.pb includes production subsets. <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/googlefonts.html#googlefonts-metadata-includes-production-subsets">googlefonts/metadata/includes_production_subsets</a></summary>
    <div>


> 
> Check METADATA.pb file includes the same subsets as the family in production.
> 




> Original proposal: https://github.com/fonttools/fontbakery/issues/2989





* 💥 **ERROR** <p>Failed with ProxyError: HTTPSConnectionPool(host='fonts.google.com', port=443): Max retries exceeded with url: /metadata/fonts (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden')))</p>
<pre><code>  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checkrunner.py&quot;, line 152, in _get_check_dependencies
    val = bool(self._get(name, identity.iterargs, condition=True))
               ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checkrunner.py&quot;, line 125, in _get
    return getattr(self.context, name)
  File &quot;/usr/local/lib/python3.13/functools.py&quot;, line 1025, in __get__
    val = self.func(instance)
  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checks/vendorspecific/googlefonts/conditions.py&quot;, line 487, in production_metadata
    return requests.get(meta_url, timeout=context.config.get(&quot;timeout&quot;)).json()
           ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/root/.local/lib/python3.13/site-packages/requests/api.py&quot;, line 87, in get
    return request(&quot;get&quot;, url, params=params, **kwargs)
  File &quot;/root/.local/lib/python3.13/site-packages/requests/api.py&quot;, line 71, in request
    return session.request(method=method, url=url, **kwargs)
           ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/root/.local/lib/python3.13/site-packages/requests/sessions.py&quot;, line 651, in request
    resp = self.send(prep, **send_kwargs)
  File &quot;/root/.local/lib/python3.13/site-packages/requests/sessions.py&quot;, line 784, in send
    r = adapter.send(request, **kwargs)
  File &quot;/root/.local/lib/python3.13/site-packages/requests/adapters.py&quot;, line 723, in send
    raise ProxyError(e, request=request)

</code></pre>
 [code: error]



</div>
</details>

<details>
    <summary>💥 <b>ERROR</b> Check if the axes match between the font and the Google Fonts version. <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/googlefonts.html#googlefonts-axes-match">googlefonts/axes_match</a></summary>
    <div>


> 
> An updated font family must include the same axes found in the Google "
> Fonts version, with the same axis ranges.
> 




> Original proposal: None





* 💥 **ERROR** <p>Failed with ProxyError: HTTPSConnectionPool(host='fonts.google.com', port=443): Max retries exceeded with url: /metadata/fonts (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden')))</p>
<pre><code>  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checkrunner.py&quot;, line 152, in _get_check_dependencies
    val = bool(self._get(name, identity.iterargs, condition=True))
               ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checkrunner.py&quot;, line 134, in _get
    return getattr(specific_thing, name)
  File &quot;/usr/local/lib/python3.13/functools.py&quot;, line 1025, in __get__
    val = self.func(instance)
  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checks/vendorspecific/googlefonts/conditions.py&quot;, line 371, in remote_style
    remote_styles = font.remote_styles
                    ^^^^^^^^^^^^^^^^^^
  File &quot;/usr/local/lib/python3.13/functools.py&quot;, line 1025, in __get__
    val = self.func(instance)
  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checks/vendorspecific/googlefonts/conditions.py&quot;, line 333, in remote_styles
    if not font.context.network or not font.listed_on_gfonts_api:
                                       ^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/usr/local/lib/python3.13/functools.py&quot;, line 1025, in __get__
    val = self.func(instance)
  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checks/vendorspecific/googlefonts/conditions.py&quot;, line 254, in listed_on_gfonts_api
    for item in font.context.production_metadata[&quot;familyMetadataList&quot;]:
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/usr/local/lib/python3.13/functools.py&quot;, line 1025, in __get__
    val = self.func(instance)
  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checks/vendorspecific/googlefonts/conditions.py&quot;, line 487, in production_metadata
    return requests.get(meta_url, timeout=context.config.get(&quot;timeout&quot;)).json()
           ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/root/.local/lib/python3.13/site-packages/requests/api.py&quot;, line 87, in get
    return request(&quot;get&quot;, url, params=params, **kwargs)
  File &quot;/root/.local/lib/python3.13/site-packages/requests/api.py&quot;, line 71, in request
    return session.request(method=method, url=url, **kwargs)
           ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/root/.local/lib/python3.13/site-packages/requests/sessions.py&quot;, line 651, in request
    resp = self.send(prep, **send_kwargs)
  File &quot;/root/.local/lib/python3.13/site-packages/requests/sessions.py&quot;, line 784, in send
    r = adapter.send(request, **kwargs)
  File &quot;/root/.local/lib/python3.13/site-packages/requests/adapters.py&quot;, line 723, in send
    raise ProxyError(e, request=request)

</code></pre>
 [code: error]



</div>
</details>

<details>
    <summary>💥 <b>ERROR</b> Check font follows the Google Fonts CJK vertical metric schema <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/googlefonts.html#googlefonts-cjk-vertical-metrics">googlefonts/cjk_vertical_metrics</a></summary>
    <div>


> 
> CJK fonts have different vertical metrics when compared to Latin fonts.
> We follow the schema developed by dr Ken Lunde for Source Han Sans and
> the Noto CJK fonts.
> 
> Our documentation includes further information:
> https://github.com/googlefonts/gf-docs/tree/main/Spec#cjk-vertical-metrics
> 




> Original proposal: https://github.com/fonttools/fontbakery/pull/2797





* 💥 **ERROR** <p>Failed with ProxyError: HTTPSConnectionPool(host='fonts.google.com', port=443): Max retries exceeded with url: /metadata/fonts (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden')))</p>
<pre><code>  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checkrunner.py&quot;, line 152, in _get_check_dependencies
    val = bool(self._get(name, identity.iterargs, condition=True))
               ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checkrunner.py&quot;, line 134, in _get
    return getattr(specific_thing, name)
  File &quot;/usr/local/lib/python3.13/functools.py&quot;, line 1025, in __get__
    val = self.func(instance)
  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checks/vendorspecific/googlefonts/conditions.py&quot;, line 254, in listed_on_gfonts_api
    for item in font.context.production_metadata[&quot;familyMetadataList&quot;]:
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/usr/local/lib/python3.13/functools.py&quot;, line 1025, in __get__
    val = self.func(instance)
  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checks/vendorspecific/googlefonts/conditions.py&quot;, line 487, in production_metadata
    return requests.get(meta_url, timeout=context.config.get(&quot;timeout&quot;)).json()
           ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/root/.local/lib/python3.13/site-packages/requests/api.py&quot;, line 87, in get
    return request(&quot;get&quot;, url, params=params, **kwargs)
  File &quot;/root/.local/lib/python3.13/site-packages/requests/api.py&quot;, line 71, in request
    return session.request(method=method, url=url, **kwargs)
           ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/root/.local/lib/python3.13/site-packages/requests/sessions.py&quot;, line 651, in request
    resp = self.send(prep, **send_kwargs)
  File &quot;/root/.local/lib/python3.13/site-packages/requests/sessions.py&quot;, line 784, in send
    r = adapter.send(request, **kwargs)
  File &quot;/root/.local/lib/python3.13/site-packages/requests/adapters.py&quot;, line 723, in send
    raise ProxyError(e, request=request)

</code></pre>
 [code: error]



</div>
</details>

<details>
    <summary>💥 <b>ERROR</b> Check if the vertical metrics of a CJK family are similar to the same family hosted on Google Fonts. <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/googlefonts.html#googlefonts-cjk-vertical-metrics-regressions">googlefonts/cjk_vertical_metrics_regressions</a></summary>
    <div>


> 
> Check CJK family has the same vertical metrics as the same family
> hosted on Google Fonts.
> 




> Original proposal: https://github.com/fonttools/fontbakery/pull/3244





* 💥 **ERROR** <p>Failed with ProxyError: HTTPSConnectionPool(host='fonts.google.com', port=443): Max retries exceeded with url: /metadata/fonts (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden')))</p>
<pre><code>  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checkrunner.py&quot;, line 152, in _get_check_dependencies
    val = bool(self._get(name, identity.iterargs, condition=True))
               ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checkrunner.py&quot;, line 134, in _get
    return getattr(specific_thing, name)
  File &quot;/usr/local/lib/python3.13/functools.py&quot;, line 1025, in __get__
    val = self.func(instance)
  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checks/vendorspecific/googlefonts/conditions.py&quot;, line 381, in regular_remote_style
    remote_styles = font.remote_styles
                    ^^^^^^^^^^^^^^^^^^
  File &quot;/usr/local/lib/python3.13/functools.py&quot;, line 1025, in __get__
    val = self.func(instance)
  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checks/vendorspecific/googlefonts/conditions.py&quot;, line 333, in remote_styles
    if not font.context.network or not font.listed_on_gfonts_api:
                                       ^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/usr/local/lib/python3.13/functools.py&quot;, line 1025, in __get__
    val = self.func(instance)
  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checks/vendorspecific/googlefonts/conditions.py&quot;, line 254, in listed_on_gfonts_api
    for item in font.context.production_metadata[&quot;familyMetadataList&quot;]:
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/usr/local/lib/python3.13/functools.py&quot;, line 1025, in __get__
    val = self.func(instance)
  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checks/vendorspecific/googlefonts/conditions.py&quot;, line 487, in production_metadata
    return requests.get(meta_url, timeout=context.config.get(&quot;timeout&quot;)).json()
           ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/root/.local/lib/python3.13/site-packages/requests/api.py&quot;, line 87, in get
    return request(&quot;get&quot;, url, params=params, **kwargs)
  File &quot;/root/.local/lib/python3.13/site-packages/requests/api.py&quot;, line 71, in request
    return session.request(method=method, url=url, **kwargs)
           ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/root/.local/lib/python3.13/site-packages/requests/sessions.py&quot;, line 651, in request
    resp = self.send(prep, **send_kwargs)
  File &quot;/root/.local/lib/python3.13/site-packages/requests/sessions.py&quot;, line 784, in send
    r = adapter.send(request, **kwargs)
  File &quot;/root/.local/lib/python3.13/site-packages/requests/adapters.py&quot;, line 723, in send
    raise ProxyError(e, request=request)

</code></pre>
 [code: error]



</div>
</details>

<details>
    <summary>💥 <b>ERROR</b> Check font follows the Google Fonts vertical metric schema <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/googlefonts.html#googlefonts-vertical-metrics">googlefonts/vertical_metrics</a></summary>
    <div>


> 
> This check generally enforces Google Fonts’ vertical metrics specifications.
> In particular:
> * lineGap must be 0
> * Sum of hhea ascender + abs(descender) + linegap must be
> between 120% and 200% of UPM
> * Warning if sum is over 150% of UPM
> 
> The threshold levels 150% (WARN) and 200% (FAIL) are somewhat arbitrarily chosen
> and may hint at a glaring mistake in the metrics calculations or UPM settings.
> 
> Our documentation includes further information:
> https://github.com/googlefonts/gf-docs/tree/main/VerticalMetrics
> 




> Original proposal: https://github.com/fonttools/fontbakery/pull/3762
> See also: https://github.com/fonttools/fontbakery/pull/3921





* 💥 **ERROR** <p>Failed with ProxyError: HTTPSConnectionPool(host='fonts.google.com', port=443): Max retries exceeded with url: /metadata/fonts (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden')))</p>
<pre><code>  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checkrunner.py&quot;, line 152, in _get_check_dependencies
    val = bool(self._get(name, identity.iterargs, condition=True))
               ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checkrunner.py&quot;, line 134, in _get
    return getattr(specific_thing, name)
  File &quot;/usr/local/lib/python3.13/functools.py&quot;, line 1025, in __get__
    val = self.func(instance)
  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checks/vendorspecific/googlefonts/conditions.py&quot;, line 254, in listed_on_gfonts_api
    for item in font.context.production_metadata[&quot;familyMetadataList&quot;]:
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/usr/local/lib/python3.13/functools.py&quot;, line 1025, in __get__
    val = self.func(instance)
  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checks/vendorspecific/googlefonts/conditions.py&quot;, line 487, in production_metadata
    return requests.get(meta_url, timeout=context.config.get(&quot;timeout&quot;)).json()
           ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/root/.local/lib/python3.13/site-packages/requests/api.py&quot;, line 87, in get
    return request(&quot;get&quot;, url, params=params, **kwargs)
  File &quot;/root/.local/lib/python3.13/site-packages/requests/api.py&quot;, line 71, in request
    return session.request(method=method, url=url, **kwargs)
           ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/root/.local/lib/python3.13/site-packages/requests/sessions.py&quot;, line 651, in request
    resp = self.send(prep, **send_kwargs)
  File &quot;/root/.local/lib/python3.13/site-packages/requests/sessions.py&quot;, line 784, in send
    r = adapter.send(request, **kwargs)
  File &quot;/root/.local/lib/python3.13/site-packages/requests/adapters.py&quot;, line 723, in send
    raise ProxyError(e, request=request)

</code></pre>
 [code: error]



</div>
</details>

<details>
    <summary>💥 <b>ERROR</b> Check if the vertical metrics of a family are similar to the same family hosted on Google Fonts. <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/googlefonts.html#googlefonts-vertical-metrics-regressions">googlefonts/vertical_metrics_regressions</a></summary>
    <div>


> 
> If the family already exists on Google Fonts, we need to ensure that the
> checked family's vertical metrics are similar. This check will test the
> following schema which was outlined in Font Bakery issue #1162 [1]:
> 
> - The family should visually have the same vertical metrics as the Regular
> style hosted on Google Fonts.
> 
> - If the family on Google Fonts has differing hhea and typo metrics, the family
> being checked should use the typo metrics for both the hhea and typo entries.
> 
> - If the family on Google Fonts has use typo metrics not enabled and the family
> being checked has it enabled, the hhea and typo metrics should use the family
> on Google Fonts winAscent and winDescent values.
> 
> - If the upms differ, the values must be scaled so the visual appearance is
> the same.
> 
> [1] https://github.com/fonttools/fontbakery/issues/1162
> 




> Original proposal: https://github.com/fonttools/fontbakery/issues/1162





* 💥 **ERROR** <p>Failed with ProxyError: HTTPSConnectionPool(host='fonts.google.com', port=443): Max retries exceeded with url: /metadata/fonts (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden')))</p>
<pre><code>  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checkrunner.py&quot;, line 152, in _get_check_dependencies
    val = bool(self._get(name, identity.iterargs, condition=True))
               ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checkrunner.py&quot;, line 134, in _get
    return getattr(specific_thing, name)
  File &quot;/usr/local/lib/python3.13/functools.py&quot;, line 1025, in __get__
    val = self.func(instance)
  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checks/vendorspecific/googlefonts/conditions.py&quot;, line 381, in regular_remote_style
    remote_styles = font.remote_styles
                    ^^^^^^^^^^^^^^^^^^
  File &quot;/usr/local/lib/python3.13/functools.py&quot;, line 1025, in __get__
    val = self.func(instance)
  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checks/vendorspecific/googlefonts/conditions.py&quot;, line 333, in remote_styles
    if not font.context.network or not font.listed_on_gfonts_api:
                                       ^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/usr/local/lib/python3.13/functools.py&quot;, line 1025, in __get__
    val = self.func(instance)
  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checks/vendorspecific/googlefonts/conditions.py&quot;, line 254, in listed_on_gfonts_api
    for item in font.context.production_metadata[&quot;familyMetadataList&quot;]:
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/usr/local/lib/python3.13/functools.py&quot;, line 1025, in __get__
    val = self.func(instance)
  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checks/vendorspecific/googlefonts/conditions.py&quot;, line 487, in production_metadata
    return requests.get(meta_url, timeout=context.config.get(&quot;timeout&quot;)).json()
           ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/root/.local/lib/python3.13/site-packages/requests/api.py&quot;, line 87, in get
    return request(&quot;get&quot;, url, params=params, **kwargs)
  File &quot;/root/.local/lib/python3.13/site-packages/requests/api.py&quot;, line 71, in request
    return session.request(method=method, url=url, **kwargs)
           ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/root/.local/lib/python3.13/site-packages/requests/sessions.py&quot;, line 651, in request
    resp = self.send(prep, **send_kwargs)
  File &quot;/root/.local/lib/python3.13/site-packages/requests/sessions.py&quot;, line 784, in send
    r = adapter.send(request, **kwargs)
  File &quot;/root/.local/lib/python3.13/site-packages/requests/adapters.py&quot;, line 723, in send
    raise ProxyError(e, request=request)

</code></pre>
 [code: error]



</div>
</details>

<details>
    <summary>🔥 <b>FAIL</b> Does METADATA.pb copyright field contain broken links? <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/googlefonts.html#googlefonts-metadata-broken-links">googlefonts/metadata/broken_links</a></summary>
    <div>


> 
> This check ensures that any URLs found within the copyright
> field of the METADATA.pb file are valid.
> 




> Original proposal: https://github.com/fonttools/fontbakery/issues/2550
> See also: https://github.com/fonttools/fontbakery/issues/4110





* 🔥 **FAIL** <p>The following links are broken in the METADATA.pb file:
<a href="https://github.com/Tasgeel-MediaWorks/csu-avva-shenouda">https://github.com/Tasgeel-MediaWorks/csu-avva-shenouda</a> (status code: 403)</p>
 [code: broken-links]



</div>
</details>

<details>
    <summary>🔥 <b>FAIL</b> Check family name for GF Guide compliance. <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/googlefonts.html#googlefonts-family-name-compliance">googlefonts/family_name_compliance</a></summary>
    <div>


> 
> Checks the family name for compliance with the Google Fonts Guide.
> https://googlefonts.github.io/gf-guide/onboarding.html#new-fonts
> 
> If you want to have your family name added to the CamelCase
> exceptions list, please submit a pull request to the
> camelcased_familyname_exceptions.txt file.
> 
> Similarly, abbreviations can be submitted to the
> abbreviations_familyname_exceptions.txt file.
> 
> These are located in the Lib/fontbakery/data/googlefonts/ directory
> of the FontBakery source code currently hosted at
> https://github.com/fonttools/fontbakery/
> 




> Original proposal: https://github.com/fonttools/fontbakery/issues/4049





* 🔥 **FAIL** <p>&quot;CSU Avva Shenouda&quot; contains an abbreviation.</p>
 [code: abbreviation]



</div>
</details>

<details>
    <summary>⚠️ <b>WARN</b> Checking font version fields (head and name table). <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/opentype.html#opentype-font-version">opentype/font_version</a></summary>
    <div>


> 
> The OpenType specification provides for two fields which contain
> the version number of the font: fontRevision in the head table,
> and nameID 5 in the name table. If these fields do not match,
> different applications will report different version numbers for
> the font.
> 




> Original proposal: https://github.com/fonttools/fontbakery/issues/4829





* ⚠️ **WARN** <p>head version is &quot;1.15100&quot; while name version string (for platform 3, encoding 1) is &quot;Version 1.15139&quot;. This matches to 3 decimal places, but is not as accurate as possible.</p>
 [code: near-mismatch]



</div>
</details>

<details>
    <summary>⚠️ <b>WARN</b> Check mark characters are in GDEF mark glyph class. <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/opentype.html#opentype-gdef-mark-chars">opentype/gdef_mark_chars</a></summary>
    <div>


> 
> Mark characters should be in the GDEF mark glyph class.
> 




> Original proposal: https://github.com/fonttools/fontbakery/issues/2877





* ⚠️ **WARN** <p>The following mark characters could be in the GDEF mark glyph class:
uni0334 (U+0334), uni0335 (U+0335), uni0336 (U+0336), uni0337 (U+0337), uni0338 (U+0338), uni0340 (U+0340), uni0341 (U+0341), uni034F (U+034F) and uni0358 (U+0358)</p>
 [code: mark-chars]



</div>
</details>

<details>
    <summary>⚠️ <b>WARN</b> Check GDEF mark glyph class doesn't have characters that are not marks. <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/opentype.html#opentype-gdef-non-mark-chars">opentype/gdef_non_mark_chars</a></summary>
    <div>


> 
> Glyphs in the GDEF mark glyph class become non-spacing and may be repositioned
> if they have mark anchors.
> 
> Only combining mark glyphs should be in that class. Any non-mark glyph
> must not be in that class, in particular spacing glyphs.
> 




> Original proposal: https://github.com/fonttools/fontbakery/issues/2877





* ⚠️ **WARN** <p>The following non-mark characters should not be in the GDEF mark glyph class:
U+02DE</p>
 [code: non-mark-chars]



</div>
</details>

<details>
    <summary>⚠️ <b>WARN</b> Check glyphs in mark glyph class are non-spacing. <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/opentype.html#opentype-gdef-spacing-marks">opentype/gdef_spacing_marks</a></summary>
    <div>


> 
> Glyphs in the GDEF mark glyph class should be non-spacing.
> 
> Spacing glyphs in the GDEF mark glyph class may have incorrect anchor
> positioning that was only intended for building composite glyphs during design.
> 




> Original proposal: https://github.com/fonttools/fontbakery/issues/2877





* ⚠️ **WARN** <p>The following glyphs seem to be spacing (because they have width &gt; 0 on the hmtx table) so they may be in the GDEF mark glyph class by mistake, or they should have zero width instead:
uni02DE (U+02DE) and uni035E (U+035E)</p>
 [code: spacing-mark-glyphs]



</div>
</details>

<details>
    <summary>⚠️ <b>WARN</b> Check accent of Lcaron, dcaron, lcaron, tcaron <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/universal.html#alt-caron">alt_caron</a></summary>
    <div>


> 
> Lcaron, dcaron, lcaron, tcaron should NOT be composed with quoteright
> or quotesingle or comma or caron(comb). It should be composed with a
> distinctive glyph which doesn't look like an apostrophe.
> 
> Source:
> https://ilovetypography.com/2009/01/24/on-diacritics/
> http://diacritics.typo.cz/index.php?id=5
> https://www.typotheque.com/articles/lcaron
> 




> Original proposal: https://github.com/fonttools/fontbakery/issues/3308







* ⚠️ **WARN** <p>uni010F is decomposed and therefore could not be checked. Please check manually.</p>
 [code: decomposed-outline]



* ⚠️ **WARN** <p>uni013D is decomposed and therefore could not be checked. Please check manually.</p>
 [code: decomposed-outline]



* ⚠️ **WARN** <p>uni013E is decomposed and therefore could not be checked. Please check manually.</p>
 [code: decomposed-outline]



* ⚠️ **WARN** <p>uni0165 is decomposed and therefore could not be checked. Please check manually.</p>
 [code: decomposed-outline]



</div>
</details>

<details>
    <summary>⚠️ <b>WARN</b> Check if each glyph has the recommended amount of contours. <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/universal.html#contour-count">contour_count</a></summary>
    <div>


> 
> Visually QAing thousands of glyphs by hand is tiring. Most glyphs can only
> be constructured in a handful of ways. This means a glyph's contour count
> will only differ slightly amongst different fonts, e.g a 'g' could either
> be 2 or 3 contours, depending on whether its double story or single story.
> 
> However, a quotedbl should have 2 contours, unless the font belongs
> to a display family.
> 
> This check currently does not cover variable fonts because there's plenty
> of alternative ways of constructing glyphs with multiple outlines for each
> feature in a VarFont. The expected contour count data for this check is
> currently optimized for the typical construction of glyphs in static fonts.
> 




> Original proposal: https://github.com/fonttools/fontbakery/issues/4829





* ⚠️ **WARN** <p>This check inspects the glyph outlines and detects the total number of contours in each of them. The expected values are infered from the typical ammounts of contours observed in a large collection of reference font families. The divergences listed below may simply indicate a significantly different design on some of your glyphs. On the other hand, some of these may flag actual bugs in the font such as glyphs mapped to an incorrect codepoint. Please consider reviewing the design and codepoint assignment of these to make sure they are correct.</p>
<p>The following glyphs do not have the recommended number of contours:</p>
<pre><code>- Glyph name: uni0105	Contours detected: 3	Expected: 2

- Glyph name: uni0119	Contours detected: 3	Expected: 2

- Glyph name: uni0172	Contours detected: 2	Expected: 1

- Glyph name: uni0173	Contours detected: 2	Expected: 1

- Glyph name: uni207C	Contours detected: 6	Expected: 2

- Glyph name: uni208C	Contours detected: 6	Expected: 2

- Glyph name: uniFFFC	Contours detected: 16	Expected: 22

- Glyph name: uni207C	Contours detected: 6	Expected: 2

- Glyph name: uni208C	Contours detected: 6	Expected: 2

- Glyph name: uniFFFC	Contours detected: 16	Expected: 22
</code></pre>
 [code: contour-count]



</div>
</details>

<details>
    <summary>⚠️ <b>WARN</b> Are there caret positions declared for every ligature? <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/universal.html#ligature-carets">ligature_carets</a></summary>
    <div>


> 
> All ligatures in a font must have corresponding caret (text cursor) positions
> defined in the GDEF table, otherwhise, users may experience issues with
> caret rendering.
> 
> If using GlyphsApp or UFOs, ligature carets can be defined as anchors with
> names starting with `caret_`. These can be compiled with fontmake as of
> version v2.4.0.
> 




> Original proposal: https://github.com/fonttools/fontbakery/issues/1225





* ⚠️ **WARN** <p>This font lacks caret position values for ligature glyphs on its GDEF table.</p>
 [code: lacks-caret-pos]



</div>
</details>

<details>
    <summary>⚠️ <b>WARN</b> Check math signs have the same width. <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/universal.html#math-signs-width">math_signs_width</a></summary>
    <div>


> 
> It is a common practice to have math signs sharing the same width
> (preferably the same width as tabular figures accross the entire font family).
> 
> This probably comes from the will to avoid additional tabular math signs
> knowing that their design can easily share the same width.
> 




> Original proposal: https://github.com/fonttools/fontbakery/issues/3832





* ⚠️ **WARN** <p>The most common width is 1155 among a set of 7 math glyphs.
The following math glyphs have a different width, though:</p>
<p>Width = 1124:
uni00F7, uni00B1</p>
 [code: width-outliers]



</div>
</details>

<details>
    <summary>⚠️ <b>WARN</b> Check there are no overlapping path segments <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/universal.html#overlapping-path-segments">overlapping_path_segments</a></summary>
    <div>


> 
> Some rasterizers encounter difficulties when rendering glyphs with
> overlapping path segments.
> 
> A path segment is a section of a path defined by two on-curve points.
> When two segments share the same coordinates, they are considered
> overlapping.
> 




> Original proposal: https://github.com/google/fonts/issues/7594#issuecomment-2401909084





* ⚠️ **WARN** <p>The following glyphs have overlapping path segments:</p>
<pre><code>* uni207C (U+207C): L&lt;&lt;61.0,780.0&gt;--&lt;61.0,863.0&gt;&gt; has the same coordinates as a previous segment.

* uni207C (U+207C): L&lt;&lt;61.0,863.0&gt;--&lt;641.0,863.0&gt;&gt; has the same coordinates as a previous segment.

* uni207C (U+207C): L&lt;&lt;641.0,863.0&gt;--&lt;641.0,780.0&gt;&gt; has the same coordinates as a previous segment.

* uni207C (U+207C): L&lt;&lt;641.0,780.0&gt;--&lt;61.0,780.0&gt;&gt; has the same coordinates as a previous segment.

* uni207C (U+207C): L&lt;&lt;61.0,780.0&gt;--&lt;61.0,863.0&gt;&gt; has the same coordinates as a previous segment.

* uni207C (U+207C): L&lt;&lt;61.0,863.0&gt;--&lt;641.0,863.0&gt;&gt; has the same coordinates as a previous segment.

* uni207C (U+207C): L&lt;&lt;641.0,863.0&gt;--&lt;641.0,780.0&gt;&gt; has the same coordinates as a previous segment.

* uni207C (U+207C): L&lt;&lt;641.0,780.0&gt;--&lt;61.0,780.0&gt;&gt; has the same coordinates as a previous segment.

* uni207C (U+207C): L&lt;&lt;61.0,1020.0&gt;--&lt;61.0,1103.0&gt;&gt; has the same coordinates as a previous segment.

* uni207C (U+207C): L&lt;&lt;61.0,1103.0&gt;--&lt;641.0,1103.0&gt;&gt; has the same coordinates as a previous segment.

* uni207C (U+207C): L&lt;&lt;641.0,1103.0&gt;--&lt;641.0,1020.0&gt;&gt; has the same coordinates as a previous segment.

* uni207C (U+207C): L&lt;&lt;641.0,1020.0&gt;--&lt;61.0,1020.0&gt;&gt; has the same coordinates as a previous segment.

* uni207C (U+207C): L&lt;&lt;61.0,1020.0&gt;--&lt;61.0,1103.0&gt;&gt; has the same coordinates as a previous segment.

* uni207C (U+207C): L&lt;&lt;61.0,1103.0&gt;--&lt;641.0,1103.0&gt;&gt; has the same coordinates as a previous segment.

* uni207C (U+207C): L&lt;&lt;641.0,1103.0&gt;--&lt;641.0,1020.0&gt;&gt; has the same coordinates as a previous segment.

* uni207C (U+207C): L&lt;&lt;641.0,1020.0&gt;--&lt;61.0,1020.0&gt;&gt; has the same coordinates as a previous segment.

* uni208C (U+208C): L&lt;&lt;61.0,250.0&gt;--&lt;61.0,333.0&gt;&gt; has the same coordinates as a previous segment.

* uni208C (U+208C): L&lt;&lt;61.0,333.0&gt;--&lt;641.0,333.0&gt;&gt; has the same coordinates as a previous segment.

* uni208C (U+208C): L&lt;&lt;641.0,333.0&gt;--&lt;641.0,250.0&gt;&gt; has the same coordinates as a previous segment.

* uni208C (U+208C): L&lt;&lt;641.0,250.0&gt;--&lt;61.0,250.0&gt;&gt; has the same coordinates as a previous segment.

* uni208C (U+208C): L&lt;&lt;61.0,250.0&gt;--&lt;61.0,333.0&gt;&gt; has the same coordinates as a previous segment.

* uni208C (U+208C): L&lt;&lt;61.0,333.0&gt;--&lt;641.0,333.0&gt;&gt; has the same coordinates as a previous segment.

* uni208C (U+208C): L&lt;&lt;641.0,333.0&gt;--&lt;641.0,250.0&gt;&gt; has the same coordinates as a previous segment.

* uni208C (U+208C): L&lt;&lt;641.0,250.0&gt;--&lt;61.0,250.0&gt;&gt; has the same coordinates as a previous segment.

* uni208C (U+208C): L&lt;&lt;61.0,490.0&gt;--&lt;61.0,573.0&gt;&gt; has the same coordinates as a previous segment.

* uni208C (U+208C): L&lt;&lt;61.0,573.0&gt;--&lt;641.0,573.0&gt;&gt; has the same coordinates as a previous segment.

* uni208C (U+208C): L&lt;&lt;641.0,573.0&gt;--&lt;641.0,490.0&gt;&gt; has the same coordinates as a previous segment.

* uni208C (U+208C): L&lt;&lt;641.0,490.0&gt;--&lt;61.0,490.0&gt;&gt; has the same coordinates as a previous segment.

* uni208C (U+208C): L&lt;&lt;61.0,490.0&gt;--&lt;61.0,573.0&gt;&gt; has the same coordinates as a previous segment.

* uni208C (U+208C): L&lt;&lt;61.0,573.0&gt;--&lt;641.0,573.0&gt;&gt; has the same coordinates as a previous segment.

* uni208C (U+208C): L&lt;&lt;641.0,573.0&gt;--&lt;641.0,490.0&gt;&gt; has the same coordinates as a previous segment.

* uni208C (U+208C): L&lt;&lt;641.0,490.0&gt;--&lt;61.0,490.0&gt;&gt; has the same coordinates as a previous segment.
</code></pre>
 [code: overlapping-path-segments]



</div>
</details>

<details>
    <summary>⚠️ <b>WARN</b> Check font contains no unreachable glyphs <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/universal.html#unreachable-glyphs">unreachable_glyphs</a></summary>
    <div>


> 
> Glyphs are either accessible directly through Unicode codepoints or through
> substitution rules.
> 
> In Color Fonts, glyphs are also referenced by the COLR table. And mathematical
> fonts also reference glyphs via the MATH table.
> 
> Any glyphs not accessible by these means are redundant and serve only
> to increase the font's file size.
> 




> Original proposal: https://github.com/fonttools/fontbakery/issues/3160





* ⚠️ **WARN** <p>The following glyphs could not be reached by codepoint or substitution rules:</p>
<pre><code>- Cross

- Equal_Sides_Cross

- God_Name

- nonmarkingreturn
</code></pre>
 [code: unreachable-glyphs]



</div>
</details>

<details>
    <summary>⚠️ <b>WARN</b> METADATA.pb: Designers are listed correctly on the Google Fonts catalog? <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/googlefonts.html#googlefonts-metadata-designer-profiles">googlefonts/metadata/designer_profiles</a></summary>
    <div>


> 
> Google Fonts has a catalog of designers.
> 
> This check ensures that the online entries of the catalog can be found based
> on the designer names listed on the METADATA.pb file.
> 
> It also validates the URLs and file formats are all correctly set.
> 




> Original proposal: https://github.com/fonttools/fontbakery/issues/3083





* ⚠️ **WARN** <p>It seems that Mina Girgis is still not listed on the designers catalog. Please submit a photo and a link to a webpage where people can learn more about the work of this designer/typefoundry.</p>
 [code: profile-not-found]



</div>
</details>

<details>
    <summary>⚠️ <b>WARN</b> METADATA.pb: Check for primary_script <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/googlefonts.html#googlefonts-metadata-primary-script">googlefonts/metadata/primary_script</a></summary>
    <div>


> 
> Try to guess font's primary script and see if that's set in METADATA.pb.
> This is an educated guess based on the number of glyphs per script in the font
> and should be taken with caution.
> 




> Original proposal: https://github.com/fonttools/fontbakery/issues/4109





* ⚠️ **WARN** <p>METADATA.pb: primary_script is 'Copt'
It should instead be 'Grek'.</p>
 [code: wrong-primary-script]



</div>
</details>

<details>
    <summary>⚠️ <b>WARN</b> Check for codepoints not covered by METADATA subsets. <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/googlefonts.html#googlefonts-metadata-unreachable-subsetting">googlefonts/metadata/unreachable_subsetting</a></summary>
    <div>


> 
> This check ensures that all encoded glyphs in the font are covered by a
> subset declared in the METADATA.pb. Google Fonts splits the font into
> a set of subset fonts based on the contents of the `subsets` field and
> the subset definitions in the `glyphsets` repository.
> 
> Any encoded glyphs which are not by any of these subset definitions
> will not be served in the subsetted fonts, and so will be unreachable to
> the end user.
> 




> Original proposal: https://github.com/fonttools/fontbakery/issues/4097
> See also: https://github.com/fonttools/fontbakery/pull/4273





* ⚠️ **WARN** <p>The following codepoints supported by the font are not covered by
any subsets defined in the font's metadata file, and will never
be served. You can solve this by either manually adding additional
subset declarations to METADATA.pb, or by editing the glyphset
definitions.</p>
<ul>
<li>U+0100 LATIN CAPITAL LETTER A WITH MACRON: try adding latin-ext</li>
<li>U+0101 LATIN SMALL LETTER A WITH MACRON: try adding latin-ext</li>
<li>U+0102 LATIN CAPITAL LETTER A WITH BREVE: try adding one of: vietnamese, latin-ext</li>
<li>U+0103 LATIN SMALL LETTER A WITH BREVE: try adding one of: vietnamese, latin-ext</li>
<li>U+0104 LATIN CAPITAL LETTER A WITH OGONEK: try adding latin-ext</li>
<li>U+0105 LATIN SMALL LETTER A WITH OGONEK: try adding latin-ext</li>
<li>U+0106 LATIN CAPITAL LETTER C WITH ACUTE: try adding latin-ext</li>
<li>U+0107 LATIN SMALL LETTER C WITH ACUTE: try adding latin-ext</li>
<li>U+0108 LATIN CAPITAL LETTER C WITH CIRCUMFLEX: try adding latin-ext</li>
<li>U+0109 LATIN SMALL LETTER C WITH CIRCUMFLEX: try adding latin-ext</li>
<li>U+010A LATIN CAPITAL LETTER C WITH DOT ABOVE: try adding latin-ext</li>
<li>U+010B LATIN SMALL LETTER C WITH DOT ABOVE: try adding latin-ext</li>
<li>U+010C LATIN CAPITAL LETTER C WITH CARON: try adding latin-ext</li>
<li>U+010D LATIN SMALL LETTER C WITH CARON: try adding latin-ext</li>
<li>U+010E LATIN CAPITAL LETTER D WITH CARON: try adding latin-ext</li>
<li>U+010F LATIN SMALL LETTER D WITH CARON: try adding latin-ext</li>
<li>U+0110 LATIN CAPITAL LETTER D WITH STROKE: try adding one of: vietnamese, latin-ext</li>
<li>U+0111 LATIN SMALL LETTER D WITH STROKE: try adding one of: vietnamese, latin-ext</li>
<li>U+0112 LATIN CAPITAL LETTER E WITH MACRON: try adding latin-ext</li>
<li>U+0113 LATIN SMALL LETTER E WITH MACRON: try adding latin-ext</li>
<li>U+0114 LATIN CAPITAL LETTER E WITH BREVE: try adding latin-ext</li>
<li>U+0115 LATIN SMALL LETTER E WITH BREVE: try adding latin-ext</li>
<li>U+0116 LATIN CAPITAL LETTER E WITH DOT ABOVE: try adding latin-ext</li>
<li>U+0117 LATIN SMALL LETTER E WITH DOT ABOVE: try adding latin-ext</li>
<li>U+0118 LATIN CAPITAL LETTER E WITH OGONEK: try adding latin-ext</li>
<li>U+0119 LATIN SMALL LETTER E WITH OGONEK: try adding latin-ext</li>
<li>U+011A LATIN CAPITAL LETTER E WITH CARON: try adding latin-ext</li>
<li>U+011B LATIN SMALL LETTER E WITH CARON: try adding latin-ext</li>
<li>U+011C LATIN CAPITAL LETTER G WITH CIRCUMFLEX: try adding latin-ext</li>
<li>U+011D LATIN SMALL LETTER G WITH CIRCUMFLEX: try adding latin-ext</li>
<li>U+011E LATIN CAPITAL LETTER G WITH BREVE: try adding latin-ext</li>
<li>U+011F LATIN SMALL LETTER G WITH BREVE: try adding latin-ext</li>
<li>U+0120 LATIN CAPITAL LETTER G WITH DOT ABOVE: try adding latin-ext</li>
<li>U+0121 LATIN SMALL LETTER G WITH DOT ABOVE: try adding latin-ext</li>
<li>U+0122 LATIN CAPITAL LETTER G WITH CEDILLA: try adding latin-ext</li>
<li>U+0123 LATIN SMALL LETTER G WITH CEDILLA: try adding latin-ext</li>
<li>U+0124 LATIN CAPITAL LETTER H WITH CIRCUMFLEX: try adding latin-ext</li>
<li>U+0125 LATIN SMALL LETTER H WITH CIRCUMFLEX: try adding latin-ext</li>
<li>U+0126 LATIN CAPITAL LETTER H WITH STROKE: try adding latin-ext</li>
<li>U+0127 LATIN SMALL LETTER H WITH STROKE: try adding latin-ext</li>
<li>U+0128 LATIN CAPITAL LETTER I WITH TILDE: try adding one of: vietnamese, latin-ext</li>
<li>U+0129 LATIN SMALL LETTER I WITH TILDE: try adding one of: vietnamese, latin-ext</li>
<li>U+012A LATIN CAPITAL LETTER I WITH MACRON: try adding latin-ext</li>
<li>U+012B LATIN SMALL LETTER I WITH MACRON: try adding latin-ext</li>
<li>U+012C LATIN CAPITAL LETTER I WITH BREVE: try adding latin-ext</li>
<li>U+012D LATIN SMALL LETTER I WITH BREVE: try adding latin-ext</li>
<li>U+012E LATIN CAPITAL LETTER I WITH OGONEK: try adding latin-ext</li>
<li>U+012F LATIN SMALL LETTER I WITH OGONEK: try adding latin-ext</li>
<li>U+0130 LATIN CAPITAL LETTER I WITH DOT ABOVE: try adding latin-ext</li>
<li>U+0132 LATIN CAPITAL LIGATURE IJ: try adding latin-ext</li>
<li>U+0133 LATIN SMALL LIGATURE IJ: try adding latin-ext</li>
<li>U+0134 LATIN CAPITAL LETTER J WITH CIRCUMFLEX: try adding latin-ext</li>
<li>U+0135 LATIN SMALL LETTER J WITH CIRCUMFLEX: try adding latin-ext</li>
<li>U+0136 LATIN CAPITAL LETTER K WITH CEDILLA: try adding latin-ext</li>
<li>U+0137 LATIN SMALL LETTER K WITH CEDILLA: try adding latin-ext</li>
<li>U+0138 LATIN SMALL LETTER KRA: try adding latin-ext</li>
<li>U+0139 LATIN CAPITAL LETTER L WITH ACUTE: try adding latin-ext</li>
<li>U+013A LATIN SMALL LETTER L WITH ACUTE: try adding latin-ext</li>
<li>U+013B LATIN CAPITAL LETTER L WITH CEDILLA: try adding latin-ext</li>
<li>U+013C LATIN SMALL LETTER L WITH CEDILLA: try adding latin-ext</li>
<li>U+013D LATIN CAPITAL LETTER L WITH CARON: try adding latin-ext</li>
<li>U+013E LATIN SMALL LETTER L WITH CARON: try adding latin-ext</li>
<li>U+013F LATIN CAPITAL LETTER L WITH MIDDLE DOT: try adding latin-ext</li>
<li>U+0140 LATIN SMALL LETTER L WITH MIDDLE DOT: try adding latin-ext</li>
<li>U+0141 LATIN CAPITAL LETTER L WITH STROKE: try adding latin-ext</li>
<li>U+0142 LATIN SMALL LETTER L WITH STROKE: try adding latin-ext</li>
<li>U+0143 LATIN CAPITAL LETTER N WITH ACUTE: try adding latin-ext</li>
<li>U+0144 LATIN SMALL LETTER N WITH ACUTE: try adding latin-ext</li>
<li>U+0145 LATIN CAPITAL LETTER N WITH CEDILLA: try adding latin-ext</li>
<li>U+0146 LATIN SMALL LETTER N WITH CEDILLA: try adding latin-ext</li>
<li>U+0147 LATIN CAPITAL LETTER N WITH CARON: try adding latin-ext</li>
<li>U+0148 LATIN SMALL LETTER N WITH CARON: try adding latin-ext</li>
<li>U+0149 LATIN SMALL LETTER N PRECEDED BY APOSTROPHE: try adding latin-ext</li>
<li>U+014A LATIN CAPITAL LETTER ENG: try adding latin-ext</li>
<li>U+014B LATIN SMALL LETTER ENG: try adding latin-ext</li>
<li>U+014C LATIN CAPITAL LETTER O WITH MACRON: try adding latin-ext</li>
<li>U+014D LATIN SMALL LETTER O WITH MACRON: try adding latin-ext</li>
<li>U+014E LATIN CAPITAL LETTER O WITH BREVE: try adding latin-ext</li>
<li>U+014F LATIN SMALL LETTER O WITH BREVE: try adding latin-ext</li>
<li>U+0150 LATIN CAPITAL LETTER O WITH DOUBLE ACUTE: try adding latin-ext</li>
<li>U+0151 LATIN SMALL LETTER O WITH DOUBLE ACUTE: try adding latin-ext</li>
<li>U+0154 LATIN CAPITAL LETTER R WITH ACUTE: try adding latin-ext</li>
<li>U+0155 LATIN SMALL LETTER R WITH ACUTE: try adding latin-ext</li>
<li>U+0156 LATIN CAPITAL LETTER R WITH CEDILLA: try adding latin-ext</li>
<li>U+0157 LATIN SMALL LETTER R WITH CEDILLA: try adding latin-ext</li>
<li>U+0158 LATIN CAPITAL LETTER R WITH CARON: try adding latin-ext</li>
<li>U+0159 LATIN SMALL LETTER R WITH CARON: try adding latin-ext</li>
<li>U+015A LATIN CAPITAL LETTER S WITH ACUTE: try adding latin-ext</li>
<li>U+015B LATIN SMALL LETTER S WITH ACUTE: try adding latin-ext</li>
<li>U+015C LATIN CAPITAL LETTER S WITH CIRCUMFLEX: try adding latin-ext</li>
<li>U+015D LATIN SMALL LETTER S WITH CIRCUMFLEX: try adding latin-ext</li>
<li>U+015E LATIN CAPITAL LETTER S WITH CEDILLA: try adding latin-ext</li>
<li>U+015F LATIN SMALL LETTER S WITH CEDILLA: try adding latin-ext</li>
<li>U+0160 LATIN CAPITAL LETTER S WITH CARON: try adding latin-ext</li>
<li>U+0161 LATIN SMALL LETTER S WITH CARON: try adding latin-ext</li>
<li>U+0162 LATIN CAPITAL LETTER T WITH CEDILLA: try adding latin-ext</li>
<li>U+0163 LATIN SMALL LETTER T WITH CEDILLA: try adding latin-ext</li>
<li>U+0164 LATIN CAPITAL LETTER T WITH CARON: try adding latin-ext</li>
<li>U+0165 LATIN SMALL LETTER T WITH CARON: try adding latin-ext</li>
<li>U+0166 LATIN CAPITAL LETTER T WITH STROKE: try adding latin-ext</li>
<li>U+0167 LATIN SMALL LETTER T WITH STROKE: try adding latin-ext</li>
<li>U+0168 LATIN CAPITAL LETTER U WITH TILDE: try adding one of: vietnamese, latin-ext</li>
<li>U+0169 LATIN SMALL LETTER U WITH TILDE: try adding one of: vietnamese, latin-ext</li>
<li>U+016A LATIN CAPITAL LETTER U WITH MACRON: try adding latin-ext</li>
<li>U+016B LATIN SMALL LETTER U WITH MACRON: try adding latin-ext</li>
<li>U+016C LATIN CAPITAL LETTER U WITH BREVE: try adding latin-ext</li>
<li>U+016D LATIN SMALL LETTER U WITH BREVE: try adding latin-ext</li>
<li>U+016E LATIN CAPITAL LETTER U WITH RING ABOVE: try adding latin-ext</li>
<li>U+016F LATIN SMALL LETTER U WITH RING ABOVE: try adding latin-ext</li>
<li>U+0170 LATIN CAPITAL LETTER U WITH DOUBLE ACUTE: try adding latin-ext</li>
<li>U+0171 LATIN SMALL LETTER U WITH DOUBLE ACUTE: try adding latin-ext</li>
<li>U+0172 LATIN CAPITAL LETTER U WITH OGONEK: try adding latin-ext</li>
<li>U+0173 LATIN SMALL LETTER U WITH OGONEK: try adding latin-ext</li>
<li>U+0174 LATIN CAPITAL LETTER W WITH CIRCUMFLEX: try adding latin-ext</li>
<li>U+0175 LATIN SMALL LETTER W WITH CIRCUMFLEX: try adding latin-ext</li>
<li>U+0176 LATIN CAPITAL LETTER Y WITH CIRCUMFLEX: try adding latin-ext</li>
<li>U+0177 LATIN SMALL LETTER Y WITH CIRCUMFLEX: try adding latin-ext</li>
<li>U+0178 LATIN CAPITAL LETTER Y WITH DIAERESIS: try adding latin-ext</li>
<li>U+0179 LATIN CAPITAL LETTER Z WITH ACUTE: try adding latin-ext</li>
<li>U+017A LATIN SMALL LETTER Z WITH ACUTE: try adding latin-ext</li>
<li>U+017B LATIN CAPITAL LETTER Z WITH DOT ABOVE: try adding latin-ext</li>
<li>U+017C LATIN SMALL LETTER Z WITH DOT ABOVE: try adding latin-ext</li>
<li>U+017D LATIN CAPITAL LETTER Z WITH CARON: try adding latin-ext</li>
<li>U+017E LATIN SMALL LETTER Z WITH CARON: try adding latin-ext</li>
<li>U+017F LATIN SMALL LETTER LONG S: try adding latin-ext</li>
<li>U+0218 LATIN CAPITAL LETTER S WITH COMMA BELOW: try adding latin-ext</li>
<li>U+0219 LATIN SMALL LETTER S WITH COMMA BELOW: try adding latin-ext</li>
<li>U+021A LATIN CAPITAL LETTER T WITH COMMA BELOW: try adding latin-ext</li>
<li>U+021B LATIN SMALL LETTER T WITH COMMA BELOW: try adding latin-ext</li>
<li>U+0237 LATIN SMALL LETTER DOTLESS J: try adding latin-ext</li>
<li>U+02B0 MODIFIER LETTER SMALL H: try adding latin-ext</li>
<li>U+02B1 MODIFIER LETTER SMALL H WITH HOOK: try adding latin-ext</li>
<li>U+02B2 MODIFIER LETTER SMALL J: try adding latin-ext</li>
<li>U+02B3 MODIFIER LETTER SMALL R: try adding latin-ext</li>
<li>U+02B4 MODIFIER LETTER SMALL TURNED R: try adding latin-ext</li>
<li>U+02B5 MODIFIER LETTER SMALL TURNED R WITH HOOK: try adding latin-ext</li>
<li>U+02B6 MODIFIER LETTER SMALL CAPITAL INVERTED R: try adding latin-ext</li>
<li>U+02B7 MODIFIER LETTER SMALL W: try adding latin-ext</li>
<li>U+02B8 MODIFIER LETTER SMALL Y: try adding latin-ext</li>
<li>U+02B9 MODIFIER LETTER PRIME: try adding latin-ext</li>
<li>U+02BA MODIFIER LETTER DOUBLE PRIME: try adding latin-ext</li>
<li>U+02BD MODIFIER LETTER REVERSED COMMA: try adding latin-ext</li>
<li>U+02BE MODIFIER LETTER RIGHT HALF RING: try adding latin-ext</li>
<li>U+02BF MODIFIER LETTER LEFT HALF RING: try adding latin-ext</li>
<li>U+02C0 MODIFIER LETTER GLOTTAL STOP: try adding latin-ext</li>
<li>U+02C1 MODIFIER LETTER REVERSED GLOTTAL STOP: try adding latin-ext</li>
<li>U+02C2 MODIFIER LETTER LEFT ARROWHEAD: try adding latin-ext</li>
<li>U+02C3 MODIFIER LETTER RIGHT ARROWHEAD: try adding latin-ext</li>
<li>U+02C4 MODIFIER LETTER UP ARROWHEAD: try adding latin-ext</li>
<li>U+02C5 MODIFIER LETTER DOWN ARROWHEAD: try adding latin-ext</li>
<li>U+02C7 CARON: try adding one of: yi, tifinagh, latin-ext, canadian-aboriginal</li>
<li>U+02C8 MODIFIER LETTER VERTICAL LINE: try adding latin-ext</li>
<li>U+02C9 MODIFIER LETTER MACRON: try adding latin-ext</li>
<li>U+02CA MODIFIER LETTER ACUTE ACCENT: try adding latin-ext</li>
<li>U+02CB MODIFIER LETTER GRAVE ACCENT: try adding latin-ext</li>
<li>U+02CC MODIFIER LETTER LOW VERTICAL LINE: try adding latin-ext</li>
<li>U+02CD MODIFIER LETTER LOW MACRON: try adding lisu</li>
<li>U+02CE MODIFIER LETTER LOW GRAVE ACCENT: try adding latin-ext</li>
<li>U+02CF MODIFIER LETTER LOW ACUTE ACCENT: try adding latin-ext</li>
<li>U+02D0 MODIFIER LETTER TRIANGULAR COLON: try adding latin-ext</li>
<li>U+02D1 MODIFIER LETTER HALF TRIANGULAR COLON: try adding latin-ext</li>
<li>U+02D2 MODIFIER LETTER CENTRED RIGHT HALF RING: try adding latin-ext</li>
<li>U+02D3 MODIFIER LETTER CENTRED LEFT HALF RING: try adding latin-ext</li>
<li>U+02D4 MODIFIER LETTER UP TACK: try adding latin-ext</li>
<li>U+02D5 MODIFIER LETTER DOWN TACK: try adding latin-ext</li>
<li>U+02D6 MODIFIER LETTER PLUS SIGN: try adding latin-ext</li>
<li>U+02D7 MODIFIER LETTER MINUS SIGN: try adding one of: thai, latin-ext</li>
<li>U+02D8 BREVE: try adding one of: yi, canadian-aboriginal</li>
<li>U+02D9 DOT ABOVE: try adding one of: yi, canadian-aboriginal</li>
<li>U+02DB OGONEK: try adding one of: yi, canadian-aboriginal</li>
<li>U+02DD DOUBLE ACUTE ACCENT: try adding latin-ext</li>
<li>U+02DE MODIFIER LETTER RHOTIC HOOK: try adding latin-ext</li>
<li>U+02DF MODIFIER LETTER CROSS ACCENT: try adding latin-ext</li>
<li>U+02E0 MODIFIER LETTER SMALL GAMMA: try adding latin-ext</li>
<li>U+02E1 MODIFIER LETTER SMALL L: try adding latin-ext</li>
<li>U+02E2 MODIFIER LETTER SMALL S: try adding latin-ext</li>
<li>U+02E3 MODIFIER LETTER SMALL X: try adding latin-ext</li>
<li>U+02E4 MODIFIER LETTER SMALL REVERSED GLOTTAL STOP: try adding latin-ext</li>
<li>U+02E5 MODIFIER LETTER EXTRA-HIGH TONE BAR: try adding latin-ext</li>
<li>U+02E6 MODIFIER LETTER HIGH TONE BAR: try adding latin-ext</li>
<li>U+02E7 MODIFIER LETTER MID TONE BAR: try adding latin-ext</li>
<li>U+02E8 MODIFIER LETTER LOW TONE BAR: try adding latin-ext</li>
<li>U+02E9 MODIFIER LETTER EXTRA-LOW TONE BAR: try adding latin-ext</li>
<li>U+02EC MODIFIER LETTER VOICING: try adding latin-ext</li>
<li>U+02ED MODIFIER LETTER UNASPIRATED: try adding latin-ext</li>
<li>U+02EE MODIFIER LETTER DOUBLE APOSTROPHE: try adding latin-ext</li>
<li>U+02EF MODIFIER LETTER LOW DOWN ARROWHEAD: try adding latin-ext</li>
<li>U+02F0 MODIFIER LETTER LOW UP ARROWHEAD: try adding latin-ext</li>
<li>U+02F1 MODIFIER LETTER LOW LEFT ARROWHEAD: try adding latin-ext</li>
<li>U+02F2 MODIFIER LETTER LOW RIGHT ARROWHEAD: try adding latin-ext</li>
<li>U+02F3 MODIFIER LETTER LOW RING: try adding latin-ext</li>
<li>U+02F4 MODIFIER LETTER MIDDLE GRAVE ACCENT: try adding latin-ext</li>
<li>U+02F5 MODIFIER LETTER MIDDLE DOUBLE GRAVE ACCENT: try adding latin-ext</li>
<li>U+02F6 MODIFIER LETTER MIDDLE DOUBLE ACUTE ACCENT: try adding latin-ext</li>
<li>U+02F7 MODIFIER LETTER LOW TILDE: try adding latin-ext</li>
<li>U+02F8 MODIFIER LETTER RAISED COLON: try adding latin-ext</li>
<li>U+02F9 MODIFIER LETTER BEGIN HIGH TONE: try adding latin-ext</li>
<li>U+02FA MODIFIER LETTER END HIGH TONE: try adding latin-ext</li>
<li>U+02FB MODIFIER LETTER BEGIN LOW TONE: try adding latin-ext</li>
<li>U+02FC MODIFIER LETTER END LOW TONE: try adding latin-ext</li>
<li>U+02FD MODIFIER LETTER SHELF: try adding latin-ext</li>
<li>U+02FE MODIFIER LETTER OPEN SHELF: try adding latin-ext</li>
<li>U+02FF MODIFIER LETTER LOW LEFT ARROW: try adding latin-ext</li>
<li>U+0306 COMBINING BREVE: try adding one of: tifinagh, old-permic</li>
<li>U+030A COMBINING RING ABOVE: try adding one of: syriac, duployan</li>
<li>U+030B COMBINING DOUBLE ACUTE ACCENT: try adding one of: osage, cherokee</li>
<li>U+030C COMBINING CARON: try adding one of: tai-le, cherokee</li>
<li>U+030D COMBINING VERTICAL LINE ABOVE: try adding sunuwar</li>
<li>U+030E COMBINING DOUBLE VERTICAL LINE ABOVE: try adding ethiopic</li>
<li>U+030F COMBINING DOUBLE GRAVE ACCENT: not included in any glyphset definition</li>
<li>U+0310 COMBINING CANDRABINDU: try adding one of: sunuwar, math</li>
<li>U+0312 COMBINING TURNED COMMA ABOVE: try adding math</li>
<li>U+0313 COMBINING COMMA ABOVE: try adding one of: old-permic, todhri</li>
<li>U+0314 COMBINING REVERSED COMMA ABOVE: not included in any glyphset definition</li>
<li>U+0315 COMBINING COMMA ABOVE RIGHT: try adding math</li>
<li>U+0316 COMBINING GRAVE ACCENT BELOW: not included in any glyphset definition</li>
<li>U+0317 COMBINING ACUTE ACCENT BELOW: not included in any glyphset definition</li>
<li>U+0318 COMBINING LEFT TACK BELOW: not included in any glyphset definition</li>
<li>U+0319 COMBINING RIGHT TACK BELOW: not included in any glyphset definition</li>
<li>U+031A COMBINING LEFT ANGLE ABOVE: try adding math</li>
<li>U+031B COMBINING HORN: not included in any glyphset definition</li>
<li>U+031C COMBINING LEFT HALF RING BELOW: not included in any glyphset definition</li>
<li>U+031D COMBINING UP TACK BELOW: not included in any glyphset definition</li>
<li>U+031E COMBINING DOWN TACK BELOW: not included in any glyphset definition</li>
<li>U+031F COMBINING PLUS SIGN BELOW: not included in any glyphset definition</li>
<li>U+0320 COMBINING MINUS SIGN BELOW: try adding syriac</li>
<li>U+0321 COMBINING PALATALIZED HOOK BELOW: not included in any glyphset definition</li>
<li>U+0322 COMBINING RETROFLEX HOOK BELOW: not included in any glyphset definition</li>
<li>U+0324 COMBINING DIAERESIS BELOW: try adding one of: syriac, duployan, cherokee</li>
<li>U+0325 COMBINING RING BELOW: try adding syriac</li>
<li>U+0326 COMBINING COMMA BELOW: try adding math</li>
<li>U+0327 COMBINING CEDILLA: try adding math</li>
<li>U+0328 COMBINING OGONEK: not included in any glyphset definition</li>
<li>U+032A COMBINING BRIDGE BELOW: not included in any glyphset definition</li>
<li>U+032B COMBINING INVERTED DOUBLE ARCH BELOW: not included in any glyphset definition</li>
<li>U+032C COMBINING CARON BELOW: try adding math</li>
<li>U+032D COMBINING CIRCUMFLEX ACCENT BELOW: try adding one of: sunuwar, syriac</li>
<li>U+032E COMBINING BREVE BELOW: try adding syriac</li>
<li>U+032F COMBINING INVERTED BREVE BELOW: try adding math</li>
<li>U+0330 COMBINING TILDE BELOW: try adding one of: syriac, math, cherokee</li>
<li>U+0331 COMBINING MACRON BELOW: try adding one of: caucasian-albanian, syriac, gothic, thai, tifinagh, sunuwar, cherokee</li>
<li>U+0332 COMBINING LOW LINE: try adding math</li>
<li>U+0333 COMBINING DOUBLE LOW LINE: try adding math</li>
<li>U+0334 COMBINING TILDE OVERLAY: not included in any glyphset definition</li>
<li>U+0335 COMBINING SHORT STROKE OVERLAY: not included in any glyphset definition</li>
<li>U+0336 COMBINING LONG STROKE OVERLAY: not included in any glyphset definition</li>
<li>U+0337 COMBINING SHORT SOLIDUS OVERLAY: not included in any glyphset definition</li>
<li>U+0338 COMBINING LONG SOLIDUS OVERLAY: try adding math</li>
<li>U+0339 COMBINING RIGHT HALF RING BELOW: not included in any glyphset definition</li>
<li>U+033A COMBINING INVERTED BRIDGE BELOW: try adding math</li>
<li>U+033B COMBINING SQUARE BELOW: not included in any glyphset definition</li>
<li>U+033C COMBINING SEAGULL BELOW: not included in any glyphset definition</li>
<li>U+033D COMBINING X ABOVE: not included in any glyphset definition</li>
<li>U+033E COMBINING VERTICAL TILDE: not included in any glyphset definition</li>
<li>U+0340 COMBINING GRAVE TONE MARK: not included in any glyphset definition</li>
<li>U+0341 COMBINING ACUTE TONE MARK: not included in any glyphset definition</li>
<li>U+0342 COMBINING GREEK PERISPOMENI: not included in any glyphset definition</li>
<li>U+0343 COMBINING GREEK KORONIS: not included in any glyphset definition</li>
<li>U+0344 COMBINING GREEK DIALYTIKA TONOS: not included in any glyphset definition</li>
<li>U+0345 COMBINING GREEK YPOGEGRAMMENI: not included in any glyphset definition</li>
<li>U+0346 COMBINING BRIDGE ABOVE: try adding math</li>
<li>U+0347 COMBINING EQUALS SIGN BELOW: not included in any glyphset definition</li>
<li>U+0348 COMBINING DOUBLE VERTICAL LINE BELOW: not included in any glyphset definition</li>
<li>U+0349 COMBINING LEFT ANGLE BELOW: not included in any glyphset definition</li>
<li>U+034A COMBINING NOT TILDE ABOVE: not included in any glyphset definition</li>
<li>U+034B COMBINING HOMOTHETIC ABOVE: not included in any glyphset definition</li>
<li>U+034C COMBINING ALMOST EQUAL TO ABOVE: not included in any glyphset definition</li>
<li>U+034D COMBINING LEFT RIGHT ARROW BELOW: try adding math</li>
<li>U+034E COMBINING UPWARDS ARROW BELOW: not included in any glyphset definition</li>
<li>U+034F COMBINING GRAPHEME JOINER: not included in any glyphset definition</li>
<li>U+0350 COMBINING RIGHT ARROWHEAD ABOVE: not included in any glyphset definition</li>
<li>U+0351 COMBINING LEFT HALF RING ABOVE: not included in any glyphset definition</li>
<li>U+0352 COMBINING FERMATA: not included in any glyphset definition</li>
<li>U+0353 COMBINING X BELOW: not included in any glyphset definition</li>
<li>U+0354 COMBINING LEFT ARROWHEAD BELOW: not included in any glyphset definition</li>
<li>U+0355 COMBINING RIGHT ARROWHEAD BELOW: not included in any glyphset definition</li>
<li>U+0356 COMBINING RIGHT ARROWHEAD AND UP ARROWHEAD BELOW: not included in any glyphset definition</li>
<li>U+0357 COMBINING RIGHT HALF RING ABOVE: not included in any glyphset definition</li>
<li>U+0358 COMBINING DOT ABOVE RIGHT: try adding osage</li>
<li>U+0359 COMBINING ASTERISK BELOW: not included in any glyphset definition</li>
<li>U+035A COMBINING DOUBLE RING BELOW: not included in any glyphset definition</li>
<li>U+035B COMBINING ZIGZAG ABOVE: not included in any glyphset definition</li>
<li>U+035C COMBINING DOUBLE BREVE BELOW: not included in any glyphset definition</li>
<li>U+035D COMBINING DOUBLE BREVE: not included in any glyphset definition</li>
<li>U+035F COMBINING DOUBLE MACRON BELOW: not included in any glyphset definition</li>
<li>U+0360 COMBINING DOUBLE TILDE: not included in any glyphset definition</li>
<li>U+0362 COMBINING DOUBLE RIGHTWARDS ARROW BELOW: not included in any glyphset definition</li>
<li>U+0363 COMBINING LATIN SMALL LETTER A: not included in any glyphset definition</li>
<li>U+0364 COMBINING LATIN SMALL LETTER E: not included in any glyphset definition</li>
<li>U+0365 COMBINING LATIN SMALL LETTER I: not included in any glyphset definition</li>
<li>U+0366 COMBINING LATIN SMALL LETTER O: not included in any glyphset definition</li>
<li>U+0367 COMBINING LATIN SMALL LETTER U: not included in any glyphset definition</li>
<li>U+0368 COMBINING LATIN SMALL LETTER C: not included in any glyphset definition</li>
<li>U+0369 COMBINING LATIN SMALL LETTER D: not included in any glyphset definition</li>
<li>U+036A COMBINING LATIN SMALL LETTER H: not included in any glyphset definition</li>
<li>U+036B COMBINING LATIN SMALL LETTER M: not included in any glyphset definition</li>
<li>U+036C COMBINING LATIN SMALL LETTER R: not included in any glyphset definition</li>
<li>U+036D COMBINING LATIN SMALL LETTER T: not included in any glyphset definition</li>
<li>U+036E COMBINING LATIN SMALL LETTER V: not included in any glyphset definition</li>
<li>U+036F COMBINING LATIN SMALL LETTER X: not included in any glyphset definition</li>
<li>U+1DC0 COMBINING DOTTED GRAVE ACCENT: not included in any glyphset definition</li>
<li>U+1DC1 COMBINING DOTTED ACUTE ACCENT: not included in any glyphset definition</li>
<li>U+1DC2 COMBINING SNAKE BELOW: not included in any glyphset definition</li>
<li>U+1DC3 COMBINING SUSPENSION MARK: not included in any glyphset definition</li>
<li>U+1DC4 COMBINING MACRON-ACUTE: not included in any glyphset definition</li>
<li>U+1DC5 COMBINING GRAVE-MACRON: not included in any glyphset definition</li>
<li>U+1DC6 COMBINING MACRON-GRAVE: not included in any glyphset definition</li>
<li>U+1DC7 COMBINING ACUTE-MACRON: not included in any glyphset definition</li>
<li>U+1DC8 COMBINING GRAVE-ACUTE-GRAVE: not included in any glyphset definition</li>
<li>U+1DC9 COMBINING ACUTE-GRAVE-ACUTE: not included in any glyphset definition</li>
<li>U+1DCA COMBINING LATIN SMALL LETTER R BELOW: not included in any glyphset definition</li>
<li>U+1DFE COMBINING LEFT ARROWHEAD ABOVE: not included in any glyphset definition</li>
<li>U+1DFF COMBINING RIGHT ARROWHEAD AND DOWN ARROWHEAD BELOW: not included in any glyphset definition</li>
<li>U+1E80 LATIN CAPITAL LETTER W WITH GRAVE: try adding latin-ext</li>
<li>U+1E81 LATIN SMALL LETTER W WITH GRAVE: try adding latin-ext</li>
<li>U+1E82 LATIN CAPITAL LETTER W WITH ACUTE: try adding latin-ext</li>
<li>U+1E83 LATIN SMALL LETTER W WITH ACUTE: try adding latin-ext</li>
<li>U+1E84 LATIN CAPITAL LETTER W WITH DIAERESIS: try adding latin-ext</li>
<li>U+1E85 LATIN SMALL LETTER W WITH DIAERESIS: try adding latin-ext</li>
<li>U+1E9E LATIN CAPITAL LETTER SHARP S: try adding latin-ext</li>
<li>U+1EF2 LATIN CAPITAL LETTER Y WITH GRAVE: try adding one of: vietnamese, latin-ext</li>
<li>U+1EF3 LATIN SMALL LETTER Y WITH GRAVE: try adding one of: vietnamese, latin-ext</li>
<li>U+1F00 GREEK SMALL LETTER ALPHA WITH PSILI: try adding greek-ext</li>
<li>U+1F01 GREEK SMALL LETTER ALPHA WITH DASIA: try adding greek-ext</li>
<li>U+1F02 GREEK SMALL LETTER ALPHA WITH PSILI AND VARIA: try adding greek-ext</li>
<li>U+1F03 GREEK SMALL LETTER ALPHA WITH DASIA AND VARIA: try adding greek-ext</li>
<li>U+1F04 GREEK SMALL LETTER ALPHA WITH PSILI AND OXIA: try adding greek-ext</li>
<li>U+1F05 GREEK SMALL LETTER ALPHA WITH DASIA AND OXIA: try adding greek-ext</li>
<li>U+1F06 GREEK SMALL LETTER ALPHA WITH PSILI AND PERISPOMENI: try adding greek-ext</li>
<li>U+1F07 GREEK SMALL LETTER ALPHA WITH DASIA AND PERISPOMENI: try adding greek-ext</li>
<li>U+1F08 GREEK CAPITAL LETTER ALPHA WITH PSILI: try adding greek-ext</li>
<li>U+1F09 GREEK CAPITAL LETTER ALPHA WITH DASIA: try adding greek-ext</li>
<li>U+1F0A GREEK CAPITAL LETTER ALPHA WITH PSILI AND VARIA: try adding greek-ext</li>
<li>U+1F0B GREEK CAPITAL LETTER ALPHA WITH DASIA AND VARIA: try adding greek-ext</li>
<li>U+1F0C GREEK CAPITAL LETTER ALPHA WITH PSILI AND OXIA: try adding greek-ext</li>
<li>U+1F0D GREEK CAPITAL LETTER ALPHA WITH DASIA AND OXIA: try adding greek-ext</li>
<li>U+1F0E GREEK CAPITAL LETTER ALPHA WITH PSILI AND PERISPOMENI: try adding greek-ext</li>
<li>U+1F0F GREEK CAPITAL LETTER ALPHA WITH DASIA AND PERISPOMENI: try adding greek-ext</li>
<li>U+1F10 GREEK SMALL LETTER EPSILON WITH PSILI: try adding greek-ext</li>
<li>U+1F11 GREEK SMALL LETTER EPSILON WITH DASIA: try adding greek-ext</li>
<li>U+1F12 GREEK SMALL LETTER EPSILON WITH PSILI AND VARIA: try adding greek-ext</li>
<li>U+1F13 GREEK SMALL LETTER EPSILON WITH DASIA AND VARIA: try adding greek-ext</li>
<li>U+1F14 GREEK SMALL LETTER EPSILON WITH PSILI AND OXIA: try adding greek-ext</li>
<li>U+1F15 GREEK SMALL LETTER EPSILON WITH DASIA AND OXIA: try adding greek-ext</li>
<li>U+1F18 GREEK CAPITAL LETTER EPSILON WITH PSILI: try adding greek-ext</li>
<li>U+1F19 GREEK CAPITAL LETTER EPSILON WITH DASIA: try adding greek-ext</li>
<li>U+1F1A GREEK CAPITAL LETTER EPSILON WITH PSILI AND VARIA: try adding greek-ext</li>
<li>U+1F1B GREEK CAPITAL LETTER EPSILON WITH DASIA AND VARIA: try adding greek-ext</li>
<li>U+1F1C GREEK CAPITAL LETTER EPSILON WITH PSILI AND OXIA: try adding greek-ext</li>
<li>U+1F1D GREEK CAPITAL LETTER EPSILON WITH DASIA AND OXIA: try adding greek-ext</li>
<li>U+1F20 GREEK SMALL LETTER ETA WITH PSILI: try adding greek-ext</li>
<li>U+1F21 GREEK SMALL LETTER ETA WITH DASIA: try adding greek-ext</li>
<li>U+1F22 GREEK SMALL LETTER ETA WITH PSILI AND VARIA: try adding greek-ext</li>
<li>U+1F23 GREEK SMALL LETTER ETA WITH DASIA AND VARIA: try adding greek-ext</li>
<li>U+1F24 GREEK SMALL LETTER ETA WITH PSILI AND OXIA: try adding greek-ext</li>
<li>U+1F25 GREEK SMALL LETTER ETA WITH DASIA AND OXIA: try adding greek-ext</li>
<li>U+1F26 GREEK SMALL LETTER ETA WITH PSILI AND PERISPOMENI: try adding greek-ext</li>
<li>U+1F27 GREEK SMALL LETTER ETA WITH DASIA AND PERISPOMENI: try adding greek-ext</li>
<li>U+1F28 GREEK CAPITAL LETTER ETA WITH PSILI: try adding greek-ext</li>
<li>U+1F29 GREEK CAPITAL LETTER ETA WITH DASIA: try adding greek-ext</li>
<li>U+1F2A GREEK CAPITAL LETTER ETA WITH PSILI AND VARIA: try adding greek-ext</li>
<li>U+1F2B GREEK CAPITAL LETTER ETA WITH DASIA AND VARIA: try adding greek-ext</li>
<li>U+1F2C GREEK CAPITAL LETTER ETA WITH PSILI AND OXIA: try adding greek-ext</li>
<li>U+1F2D GREEK CAPITAL LETTER ETA WITH DASIA AND OXIA: try adding greek-ext</li>
<li>U+1F2E GREEK CAPITAL LETTER ETA WITH PSILI AND PERISPOMENI: try adding greek-ext</li>
<li>U+1F2F GREEK CAPITAL LETTER ETA WITH DASIA AND PERISPOMENI: try adding greek-ext</li>
<li>U+1F30 GREEK SMALL LETTER IOTA WITH PSILI: try adding greek-ext</li>
<li>U+1F31 GREEK SMALL LETTER IOTA WITH DASIA: try adding greek-ext</li>
<li>U+1F32 GREEK SMALL LETTER IOTA WITH PSILI AND VARIA: try adding greek-ext</li>
<li>U+1F33 GREEK SMALL LETTER IOTA WITH DASIA AND VARIA: try adding greek-ext</li>
<li>U+1F34 GREEK SMALL LETTER IOTA WITH PSILI AND OXIA: try adding greek-ext</li>
<li>U+1F35 GREEK SMALL LETTER IOTA WITH DASIA AND OXIA: try adding greek-ext</li>
<li>U+1F36 GREEK SMALL LETTER IOTA WITH PSILI AND PERISPOMENI: try adding greek-ext</li>
<li>U+1F37 GREEK SMALL LETTER IOTA WITH DASIA AND PERISPOMENI: try adding greek-ext</li>
<li>U+1F38 GREEK CAPITAL LETTER IOTA WITH PSILI: try adding greek-ext</li>
<li>U+1F39 GREEK CAPITAL LETTER IOTA WITH DASIA: try adding greek-ext</li>
<li>U+1F3A GREEK CAPITAL LETTER IOTA WITH PSILI AND VARIA: try adding greek-ext</li>
<li>U+1F3B GREEK CAPITAL LETTER IOTA WITH DASIA AND VARIA: try adding greek-ext</li>
<li>U+1F3C GREEK CAPITAL LETTER IOTA WITH PSILI AND OXIA: try adding greek-ext</li>
<li>U+1F3D GREEK CAPITAL LETTER IOTA WITH DASIA AND OXIA: try adding greek-ext</li>
<li>U+1F3E GREEK CAPITAL LETTER IOTA WITH PSILI AND PERISPOMENI: try adding greek-ext</li>
<li>U+1F3F GREEK CAPITAL LETTER IOTA WITH DASIA AND PERISPOMENI: try adding greek-ext</li>
<li>U+1F40 GREEK SMALL LETTER OMICRON WITH PSILI: try adding greek-ext</li>
<li>U+1F41 GREEK SMALL LETTER OMICRON WITH DASIA: try adding greek-ext</li>
<li>U+1F42 GREEK SMALL LETTER OMICRON WITH PSILI AND VARIA: try adding greek-ext</li>
<li>U+1F43 GREEK SMALL LETTER OMICRON WITH DASIA AND VARIA: try adding greek-ext</li>
<li>U+1F44 GREEK SMALL LETTER OMICRON WITH PSILI AND OXIA: try adding greek-ext</li>
<li>U+1F45 GREEK SMALL LETTER OMICRON WITH DASIA AND OXIA: try adding greek-ext</li>
<li>U+1F48 GREEK CAPITAL LETTER OMICRON WITH PSILI: try adding greek-ext</li>
<li>U+1F49 GREEK CAPITAL LETTER OMICRON WITH DASIA: try adding greek-ext</li>
<li>U+1F4A GREEK CAPITAL LETTER OMICRON WITH PSILI AND VARIA: try adding greek-ext</li>
<li>U+1F4B GREEK CAPITAL LETTER OMICRON WITH DASIA AND VARIA: try adding greek-ext</li>
<li>U+1F4C GREEK CAPITAL LETTER OMICRON WITH PSILI AND OXIA: try adding greek-ext</li>
<li>U+1F4D GREEK CAPITAL LETTER OMICRON WITH DASIA AND OXIA: try adding greek-ext</li>
<li>U+1F50 GREEK SMALL LETTER UPSILON WITH PSILI: try adding greek-ext</li>
<li>U+1F51 GREEK SMALL LETTER UPSILON WITH DASIA: try adding greek-ext</li>
<li>U+1F52 GREEK SMALL LETTER UPSILON WITH PSILI AND VARIA: try adding greek-ext</li>
<li>U+1F53 GREEK SMALL LETTER UPSILON WITH DASIA AND VARIA: try adding greek-ext</li>
<li>U+1F54 GREEK SMALL LETTER UPSILON WITH PSILI AND OXIA: try adding greek-ext</li>
<li>U+1F55 GREEK SMALL LETTER UPSILON WITH DASIA AND OXIA: try adding greek-ext</li>
<li>U+1F56 GREEK SMALL LETTER UPSILON WITH PSILI AND PERISPOMENI: try adding greek-ext</li>
<li>U+1F57 GREEK SMALL LETTER UPSILON WITH DASIA AND PERISPOMENI: try adding greek-ext</li>
<li>U+1F59 GREEK CAPITAL LETTER UPSILON WITH DASIA: try adding greek-ext</li>
<li>U+1F5B GREEK CAPITAL LETTER UPSILON WITH DASIA AND VARIA: try adding greek-ext</li>
<li>U+1F5D GREEK CAPITAL LETTER UPSILON WITH DASIA AND OXIA: try adding greek-ext</li>
<li>U+1F5F GREEK CAPITAL LETTER UPSILON WITH DASIA AND PERISPOMENI: try adding greek-ext</li>
<li>U+1F60 GREEK SMALL LETTER OMEGA WITH PSILI: try adding greek-ext</li>
<li>U+1F61 GREEK SMALL LETTER OMEGA WITH DASIA: try adding greek-ext</li>
<li>U+1F62 GREEK SMALL LETTER OMEGA WITH PSILI AND VARIA: try adding greek-ext</li>
<li>U+1F63 GREEK SMALL LETTER OMEGA WITH DASIA AND VARIA: try adding greek-ext</li>
<li>U+1F64 GREEK SMALL LETTER OMEGA WITH PSILI AND OXIA: try adding greek-ext</li>
<li>U+1F65 GREEK SMALL LETTER OMEGA WITH DASIA AND OXIA: try adding greek-ext</li>
<li>U+1F66 GREEK SMALL LETTER OMEGA WITH PSILI AND PERISPOMENI: try adding greek-ext</li>
<li>U+1F67 GREEK SMALL LETTER OMEGA WITH DASIA AND PERISPOMENI: try adding greek-ext</li>
<li>U+1F68 GREEK CAPITAL LETTER OMEGA WITH PSILI: try adding greek-ext</li>
<li>U+1F69 GREEK CAPITAL LETTER OMEGA WITH DASIA: try adding greek-ext</li>
<li>U+1F6A GREEK CAPITAL LETTER OMEGA WITH PSILI AND VARIA: try adding greek-ext</li>
<li>U+1F6B GREEK CAPITAL LETTER OMEGA WITH DASIA AND VARIA: try adding greek-ext</li>
<li>U+1F6C GREEK CAPITAL LETTER OMEGA WITH PSILI AND OXIA: try adding greek-ext</li>
<li>U+1F6D GREEK CAPITAL LETTER OMEGA WITH DASIA AND OXIA: try adding greek-ext</li>
<li>U+1F6E GREEK CAPITAL LETTER OMEGA WITH PSILI AND PERISPOMENI: try adding greek-ext</li>
<li>U+1F6F GREEK CAPITAL LETTER OMEGA WITH DASIA AND PERISPOMENI: try adding greek-ext</li>
<li>U+1F70 GREEK SMALL LETTER ALPHA WITH VARIA: try adding greek-ext</li>
<li>U+1F71 GREEK SMALL LETTER ALPHA WITH OXIA: try adding greek-ext</li>
<li>U+1F72 GREEK SMALL LETTER EPSILON WITH VARIA: try adding greek-ext</li>
<li>U+1F73 GREEK SMALL LETTER EPSILON WITH OXIA: try adding greek-ext</li>
<li>U+1F74 GREEK SMALL LETTER ETA WITH VARIA: try adding greek-ext</li>
<li>U+1F75 GREEK SMALL LETTER ETA WITH OXIA: try adding greek-ext</li>
<li>U+1F76 GREEK SMALL LETTER IOTA WITH VARIA: try adding greek-ext</li>
<li>U+1F77 GREEK SMALL LETTER IOTA WITH OXIA: try adding greek-ext</li>
<li>U+1F78 GREEK SMALL LETTER OMICRON WITH VARIA: try adding greek-ext</li>
<li>U+1F79 GREEK SMALL LETTER OMICRON WITH OXIA: try adding greek-ext</li>
<li>U+1F7A GREEK SMALL LETTER UPSILON WITH VARIA: try adding greek-ext</li>
<li>U+1F7B GREEK SMALL LETTER UPSILON WITH OXIA: try adding greek-ext</li>
<li>U+1F7C GREEK SMALL LETTER OMEGA WITH VARIA: try adding greek-ext</li>
<li>U+1F7D GREEK SMALL LETTER OMEGA WITH OXIA: try adding greek-ext</li>
<li>U+1F80 GREEK SMALL LETTER ALPHA WITH PSILI AND YPOGEGRAMMENI: try adding greek-ext</li>
<li>U+1F81 GREEK SMALL LETTER ALPHA WITH DASIA AND YPOGEGRAMMENI: try adding greek-ext</li>
<li>U+1F82 GREEK SMALL LETTER ALPHA WITH PSILI AND VARIA AND YPOGEGRAMMENI: try adding greek-ext</li>
<li>U+1F83 GREEK SMALL LETTER ALPHA WITH DASIA AND VARIA AND YPOGEGRAMMENI: try adding greek-ext</li>
<li>U+1F84 GREEK SMALL LETTER ALPHA WITH PSILI AND OXIA AND YPOGEGRAMMENI: try adding greek-ext</li>
<li>U+1F85 GREEK SMALL LETTER ALPHA WITH DASIA AND OXIA AND YPOGEGRAMMENI: try adding greek-ext</li>
<li>U+1F86 GREEK SMALL LETTER ALPHA WITH PSILI AND PERISPOMENI AND YPOGEGRAMMENI: try adding greek-ext</li>
<li>U+1F87 GREEK SMALL LETTER ALPHA WITH DASIA AND PERISPOMENI AND YPOGEGRAMMENI: try adding greek-ext</li>
<li>U+1F88 GREEK CAPITAL LETTER ALPHA WITH PSILI AND PROSGEGRAMMENI: try adding greek-ext</li>
<li>U+1F89 GREEK CAPITAL LETTER ALPHA WITH DASIA AND PROSGEGRAMMENI: try adding greek-ext</li>
<li>U+1F8A GREEK CAPITAL LETTER ALPHA WITH PSILI AND VARIA AND PROSGEGRAMMENI: try adding greek-ext</li>
<li>U+1F8B GREEK CAPITAL LETTER ALPHA WITH DASIA AND VARIA AND PROSGEGRAMMENI: try adding greek-ext</li>
<li>U+1F8C GREEK CAPITAL LETTER ALPHA WITH PSILI AND OXIA AND PROSGEGRAMMENI: try adding greek-ext</li>
<li>U+1F8D GREEK CAPITAL LETTER ALPHA WITH DASIA AND OXIA AND PROSGEGRAMMENI: try adding greek-ext</li>
<li>U+1F8E GREEK CAPITAL LETTER ALPHA WITH PSILI AND PERISPOMENI AND PROSGEGRAMMENI: try adding greek-ext</li>
<li>U+1F8F GREEK CAPITAL LETTER ALPHA WITH DASIA AND PERISPOMENI AND PROSGEGRAMMENI: try adding greek-ext</li>
<li>U+1F90 GREEK SMALL LETTER ETA WITH PSILI AND YPOGEGRAMMENI: try adding greek-ext</li>
<li>U+1F91 GREEK SMALL LETTER ETA WITH DASIA AND YPOGEGRAMMENI: try adding greek-ext</li>
<li>U+1F92 GREEK SMALL LETTER ETA WITH PSILI AND VARIA AND YPOGEGRAMMENI: try adding greek-ext</li>
<li>U+1F93 GREEK SMALL LETTER ETA WITH DASIA AND VARIA AND YPOGEGRAMMENI: try adding greek-ext</li>
<li>U+1F94 GREEK SMALL LETTER ETA WITH PSILI AND OXIA AND YPOGEGRAMMENI: try adding greek-ext</li>
<li>U+1F95 GREEK SMALL LETTER ETA WITH DASIA AND OXIA AND YPOGEGRAMMENI: try adding greek-ext</li>
<li>U+1F96 GREEK SMALL LETTER ETA WITH PSILI AND PERISPOMENI AND YPOGEGRAMMENI: try adding greek-ext</li>
<li>U+1F97 GREEK SMALL LETTER ETA WITH DASIA AND PERISPOMENI AND YPOGEGRAMMENI: try adding greek-ext</li>
<li>U+1F98 GREEK CAPITAL LETTER ETA WITH PSILI AND PROSGEGRAMMENI: try adding greek-ext</li>
<li>U+1F99 GREEK CAPITAL LETTER ETA WITH DASIA AND PROSGEGRAMMENI: try adding greek-ext</li>
<li>U+1F9A GREEK CAPITAL LETTER ETA WITH PSILI AND VARIA AND PROSGEGRAMMENI: try adding greek-ext</li>
<li>U+1F9B GREEK CAPITAL LETTER ETA WITH DASIA AND VARIA AND PROSGEGRAMMENI: try adding greek-ext</li>
<li>U+1F9C GREEK CAPITAL LETTER ETA WITH PSILI AND OXIA AND PROSGEGRAMMENI: try adding greek-ext</li>
<li>U+1F9D GREEK CAPITAL LETTER ETA WITH DASIA AND OXIA AND PROSGEGRAMMENI: try adding greek-ext</li>
<li>U+1F9E GREEK CAPITAL LETTER ETA WITH PSILI AND PERISPOMENI AND PROSGEGRAMMENI: try adding greek-ext</li>
<li>U+1F9F GREEK CAPITAL LETTER ETA WITH DASIA AND PERISPOMENI AND PROSGEGRAMMENI: try adding greek-ext</li>
<li>U+1FA0 GREEK SMALL LETTER OMEGA WITH PSILI AND YPOGEGRAMMENI: try adding greek-ext</li>
<li>U+1FA1 GREEK SMALL LETTER OMEGA WITH DASIA AND YPOGEGRAMMENI: try adding greek-ext</li>
<li>U+1FA2 GREEK SMALL LETTER OMEGA WITH PSILI AND VARIA AND YPOGEGRAMMENI: try adding greek-ext</li>
<li>U+1FA3 GREEK SMALL LETTER OMEGA WITH DASIA AND VARIA AND YPOGEGRAMMENI: try adding greek-ext</li>
<li>U+1FA4 GREEK SMALL LETTER OMEGA WITH PSILI AND OXIA AND YPOGEGRAMMENI: try adding greek-ext</li>
<li>U+1FA5 GREEK SMALL LETTER OMEGA WITH DASIA AND OXIA AND YPOGEGRAMMENI: try adding greek-ext</li>
<li>U+1FA6 GREEK SMALL LETTER OMEGA WITH PSILI AND PERISPOMENI AND YPOGEGRAMMENI: try adding greek-ext</li>
<li>U+1FA7 GREEK SMALL LETTER OMEGA WITH DASIA AND PERISPOMENI AND YPOGEGRAMMENI: try adding greek-ext</li>
<li>U+1FA8 GREEK CAPITAL LETTER OMEGA WITH PSILI AND PROSGEGRAMMENI: try adding greek-ext</li>
<li>U+1FA9 GREEK CAPITAL LETTER OMEGA WITH DASIA AND PROSGEGRAMMENI: try adding greek-ext</li>
<li>U+1FAA GREEK CAPITAL LETTER OMEGA WITH PSILI AND VARIA AND PROSGEGRAMMENI: try adding greek-ext</li>
<li>U+1FAB GREEK CAPITAL LETTER OMEGA WITH DASIA AND VARIA AND PROSGEGRAMMENI: try adding greek-ext</li>
<li>U+1FAC GREEK CAPITAL LETTER OMEGA WITH PSILI AND OXIA AND PROSGEGRAMMENI: try adding greek-ext</li>
<li>U+1FAD GREEK CAPITAL LETTER OMEGA WITH DASIA AND OXIA AND PROSGEGRAMMENI: try adding greek-ext</li>
<li>U+1FAE GREEK CAPITAL LETTER OMEGA WITH PSILI AND PERISPOMENI AND PROSGEGRAMMENI: try adding greek-ext</li>
<li>U+1FAF GREEK CAPITAL LETTER OMEGA WITH DASIA AND PERISPOMENI AND PROSGEGRAMMENI: try adding greek-ext</li>
<li>U+1FB0 GREEK SMALL LETTER ALPHA WITH VRACHY: try adding greek-ext</li>
<li>U+1FB1 GREEK SMALL LETTER ALPHA WITH MACRON: try adding greek-ext</li>
<li>U+1FB2 GREEK SMALL LETTER ALPHA WITH VARIA AND YPOGEGRAMMENI: try adding greek-ext</li>
<li>U+1FB3 GREEK SMALL LETTER ALPHA WITH YPOGEGRAMMENI: try adding greek-ext</li>
<li>U+1FB4 GREEK SMALL LETTER ALPHA WITH OXIA AND YPOGEGRAMMENI: try adding greek-ext</li>
<li>U+1FB6 GREEK SMALL LETTER ALPHA WITH PERISPOMENI: try adding greek-ext</li>
<li>U+1FB7 GREEK SMALL LETTER ALPHA WITH PERISPOMENI AND YPOGEGRAMMENI: try adding greek-ext</li>
<li>U+1FB8 GREEK CAPITAL LETTER ALPHA WITH VRACHY: try adding greek-ext</li>
<li>U+1FB9 GREEK CAPITAL LETTER ALPHA WITH MACRON: try adding greek-ext</li>
<li>U+1FBA GREEK CAPITAL LETTER ALPHA WITH VARIA: try adding greek-ext</li>
<li>U+1FBB GREEK CAPITAL LETTER ALPHA WITH OXIA: try adding greek-ext</li>
<li>U+1FBC GREEK CAPITAL LETTER ALPHA WITH PROSGEGRAMMENI: try adding greek-ext</li>
<li>U+1FBD GREEK KORONIS: try adding greek-ext</li>
<li>U+1FBE GREEK PROSGEGRAMMENI: try adding greek-ext</li>
<li>U+1FBF GREEK PSILI: try adding greek-ext</li>
<li>U+1FC0 GREEK PERISPOMENI: try adding greek-ext</li>
<li>U+1FC1 GREEK DIALYTIKA AND PERISPOMENI: try adding greek-ext</li>
<li>U+1FC2 GREEK SMALL LETTER ETA WITH VARIA AND YPOGEGRAMMENI: try adding greek-ext</li>
<li>U+1FC3 GREEK SMALL LETTER ETA WITH YPOGEGRAMMENI: try adding greek-ext</li>
<li>U+1FC4 GREEK SMALL LETTER ETA WITH OXIA AND YPOGEGRAMMENI: try adding greek-ext</li>
<li>U+1FC6 GREEK SMALL LETTER ETA WITH PERISPOMENI: try adding greek-ext</li>
<li>U+1FC7 GREEK SMALL LETTER ETA WITH PERISPOMENI AND YPOGEGRAMMENI: try adding greek-ext</li>
<li>U+1FC8 GREEK CAPITAL LETTER EPSILON WITH VARIA: try adding greek-ext</li>
<li>U+1FC9 GREEK CAPITAL LETTER EPSILON WITH OXIA: try adding greek-ext</li>
<li>U+1FCA GREEK CAPITAL LETTER ETA WITH VARIA: try adding greek-ext</li>
<li>U+1FCB GREEK CAPITAL LETTER ETA WITH OXIA: try adding greek-ext</li>
<li>U+1FCC GREEK CAPITAL LETTER ETA WITH PROSGEGRAMMENI: try adding greek-ext</li>
<li>U+1FCD GREEK PSILI AND VARIA: try adding greek-ext</li>
<li>U+1FCE GREEK PSILI AND OXIA: try adding greek-ext</li>
<li>U+1FCF GREEK PSILI AND PERISPOMENI: try adding greek-ext</li>
<li>U+1FD0 GREEK SMALL LETTER IOTA WITH VRACHY: try adding greek-ext</li>
<li>U+1FD1 GREEK SMALL LETTER IOTA WITH MACRON: try adding greek-ext</li>
<li>U+1FD2 GREEK SMALL LETTER IOTA WITH DIALYTIKA AND VARIA: try adding greek-ext</li>
<li>U+1FD3 GREEK SMALL LETTER IOTA WITH DIALYTIKA AND OXIA: try adding greek-ext</li>
<li>U+1FD6 GREEK SMALL LETTER IOTA WITH PERISPOMENI: try adding greek-ext</li>
<li>U+1FD7 GREEK SMALL LETTER IOTA WITH DIALYTIKA AND PERISPOMENI: try adding greek-ext</li>
<li>U+1FD8 GREEK CAPITAL LETTER IOTA WITH VRACHY: try adding greek-ext</li>
<li>U+1FD9 GREEK CAPITAL LETTER IOTA WITH MACRON: try adding greek-ext</li>
<li>U+1FDA GREEK CAPITAL LETTER IOTA WITH VARIA: try adding greek-ext</li>
<li>U+1FDB GREEK CAPITAL LETTER IOTA WITH OXIA: try adding greek-ext</li>
<li>U+1FDD GREEK DASIA AND VARIA: try adding greek-ext</li>
<li>U+1FDE GREEK DASIA AND OXIA: try adding greek-ext</li>
<li>U+1FDF GREEK DASIA AND PERISPOMENI: try adding greek-ext</li>
<li>U+1FE0 GREEK SMALL LETTER UPSILON WITH VRACHY: try adding greek-ext</li>
<li>U+1FE1 GREEK SMALL LETTER UPSILON WITH MACRON: try adding greek-ext</li>
<li>U+1FE2 GREEK SMALL LETTER UPSILON WITH DIALYTIKA AND VARIA: try adding greek-ext</li>
<li>U+1FE3 GREEK SMALL LETTER UPSILON WITH DIALYTIKA AND OXIA: try adding greek-ext</li>
<li>U+1FE4 GREEK SMALL LETTER RHO WITH PSILI: try adding greek-ext</li>
<li>U+1FE5 GREEK SMALL LETTER RHO WITH DASIA: try adding greek-ext</li>
<li>U+1FE6 GREEK SMALL LETTER UPSILON WITH PERISPOMENI: try adding greek-ext</li>
<li>U+1FE7 GREEK SMALL LETTER UPSILON WITH DIALYTIKA AND PERISPOMENI: try adding greek-ext</li>
<li>U+1FE8 GREEK CAPITAL LETTER UPSILON WITH VRACHY: try adding greek-ext</li>
<li>U+1FE9 GREEK CAPITAL LETTER UPSILON WITH MACRON: try adding greek-ext</li>
<li>U+1FEA GREEK CAPITAL LETTER UPSILON WITH VARIA: try adding greek-ext</li>
<li>U+1FEB GREEK CAPITAL LETTER UPSILON WITH OXIA: try adding greek-ext</li>
<li>U+1FEC GREEK CAPITAL LETTER RHO WITH DASIA: try adding greek-ext</li>
<li>U+1FED GREEK DIALYTIKA AND VARIA: try adding greek-ext</li>
<li>U+1FEE GREEK DIALYTIKA AND OXIA: try adding greek-ext</li>
<li>U+1FEF GREEK VARIA: try adding greek-ext</li>
<li>U+1FF2 GREEK SMALL LETTER OMEGA WITH VARIA AND YPOGEGRAMMENI: try adding greek-ext</li>
<li>U+1FF3 GREEK SMALL LETTER OMEGA WITH YPOGEGRAMMENI: try adding greek-ext</li>
<li>U+1FF4 GREEK SMALL LETTER OMEGA WITH OXIA AND YPOGEGRAMMENI: try adding greek-ext</li>
<li>U+1FF6 GREEK SMALL LETTER OMEGA WITH PERISPOMENI: try adding greek-ext</li>
<li>U+1FF7 GREEK SMALL LETTER OMEGA WITH PERISPOMENI AND YPOGEGRAMMENI: try adding greek-ext</li>
<li>U+1FF8 GREEK CAPITAL LETTER OMICRON WITH VARIA: try adding greek-ext</li>
<li>U+1FF9 GREEK CAPITAL LETTER OMICRON WITH OXIA: try adding greek-ext</li>
<li>U+1FFA GREEK CAPITAL LETTER OMEGA WITH VARIA: try adding greek-ext</li>
<li>U+1FFB GREEK CAPITAL LETTER OMEGA WITH OXIA: try adding greek-ext</li>
<li>U+1FFC GREEK CAPITAL LETTER OMEGA WITH PROSGEGRAMMENI: try adding greek-ext</li>
<li>U+1FFD GREEK OXIA: try adding greek-ext</li>
<li>U+1FFE GREEK DASIA: try adding greek-ext</li>
<li>U+2000 EN QUAD: try adding symbols2</li>
<li>U+2001 EM QUAD: try adding symbols2</li>
<li>U+2003 EM SPACE: try adding nushu</li>
<li>U+2004 THREE-PER-EM SPACE: try adding symbols2</li>
<li>U+2005 FOUR-PER-EM SPACE: try adding symbols2</li>
<li>U+2006 SIX-PER-EM SPACE: try adding symbols2</li>
<li>U+2007 FIGURE SPACE: try adding symbols2</li>
<li>U+2008 PUNCTUATION SPACE: try adding symbols2</li>
<li>U+200A HAIR SPACE: try adding symbols2</li>
<li>U+2011 NON-BREAKING HYPHEN: try adding one of: yi, arabic, syloti-nagri</li>
<li>U+2012 FIGURE DASH: not included in any glyphset definition</li>
<li>U+2015 HORIZONTAL BAR: try adding adlam</li>
<li>U+2017 DOUBLE LOW LINE: try adding math</li>
<li>U+201B SINGLE HIGH-REVERSED-9 QUOTATION MARK: try adding adlam</li>
<li>U+201F DOUBLE HIGH-REVERSED-9 QUOTATION MARK: not included in any glyphset definition</li>
<li>U+2020 DAGGER: try adding one of: latin-ext, adlam</li>
<li>U+2021 DOUBLE DAGGER: try adding adlam</li>
<li>U+202F NARROW NO-BREAK SPACE: try adding one of: yi, phags-pa, mongolian</li>
<li>U+2030 PER MILLE SIGN: try adding adlam</li>
<li>U+2034 TRIPLE PRIME: try adding math</li>
<li>U+203C DOUBLE EXCLAMATION MARK: try adding math</li>
<li>U+203E OVERLINE: not included in any glyphset definition</li>
<li>U+205E VERTICAL FOUR DOTS: try adding old-hungarian</li>
<li>U+2070 SUPERSCRIPT ZERO: try adding math</li>
<li>U+2074 SUPERSCRIPT FOUR: try adding math</li>
<li>U+2075 SUPERSCRIPT FIVE: try adding math</li>
<li>U+2076 SUPERSCRIPT SIX: try adding math</li>
<li>U+2077 SUPERSCRIPT SEVEN: try adding math</li>
<li>U+2078 SUPERSCRIPT EIGHT: try adding math</li>
<li>U+2079 SUPERSCRIPT NINE: try adding math</li>
<li>U+207A SUPERSCRIPT PLUS SIGN: try adding math</li>
<li>U+207B SUPERSCRIPT MINUS: try adding math</li>
<li>U+207C SUPERSCRIPT EQUALS SIGN: try adding math</li>
<li>U+207D SUPERSCRIPT LEFT PARENTHESIS: try adding math</li>
<li>U+207E SUPERSCRIPT RIGHT PARENTHESIS: try adding math</li>
<li>U+2080 SUBSCRIPT ZERO: try adding math</li>
<li>U+2081 SUBSCRIPT ONE: try adding math</li>
<li>U+2082 SUBSCRIPT TWO: try adding math</li>
<li>U+2083 SUBSCRIPT THREE: try adding math</li>
<li>U+2084 SUBSCRIPT FOUR: try adding math</li>
<li>U+2085 SUBSCRIPT FIVE: try adding math</li>
<li>U+2086 SUBSCRIPT SIX: try adding math</li>
<li>U+2087 SUBSCRIPT SEVEN: try adding math</li>
<li>U+2088 SUBSCRIPT EIGHT: try adding math</li>
<li>U+2089 SUBSCRIPT NINE: try adding math</li>
<li>U+208A SUBSCRIPT PLUS SIGN: try adding math</li>
<li>U+208B SUBSCRIPT MINUS: try adding math</li>
<li>U+208C SUBSCRIPT EQUALS SIGN: try adding math</li>
<li>U+208D SUBSCRIPT LEFT PARENTHESIS: try adding math</li>
<li>U+208E SUBSCRIPT RIGHT PARENTHESIS: try adding math</li>
<li>U+25A0 BLACK SQUARE: try adding symbols</li>
<li>U+25A1 WHITE SQUARE: try adding symbols</li>
<li>U+25AA BLACK SMALL SQUARE: try adding symbols</li>
<li>U+25AB WHITE SMALL SQUARE: try adding symbols</li>
<li>U+25AC BLACK RECTANGLE: try adding symbols</li>
<li>U+25B2 BLACK UP-POINTING TRIANGLE: try adding symbols</li>
<li>U+25BA BLACK RIGHT-POINTING POINTER: try adding symbols</li>
<li>U+25BC BLACK DOWN-POINTING TRIANGLE: try adding symbols</li>
<li>U+25C4 BLACK LEFT-POINTING POINTER: try adding symbols</li>
<li>U+25CA LOZENGE: try adding one of: math, symbols</li>
<li>U+25CB WHITE CIRCLE: try adding symbols</li>
<li>U+25CF BLACK CIRCLE: try adding symbols</li>
<li>U+25D8 INVERSE BULLET: try adding symbols</li>
<li>U+25D9 INVERSE WHITE CIRCLE: try adding symbols</li>
<li>U+25E6 WHITE BULLET: try adding symbols</li>
<li>U+FB01 LATIN SMALL LIGATURE FI: not included in any glyphset definition</li>
<li>U+FB02 LATIN SMALL LIGATURE FL: not included in any glyphset definition</li>
<li>U+FFFC OBJECT REPLACEMENT CHARACTER: not included in any glyphset definition</li>
</ul>
<p>Or you can add the above codepoints to one of the subsets supported by the font: <code>coptic</code>, <code>greek</code>, <code>latin</code>, <code>menu</code></p>
 [code: unreachable-subsetting]



</div>
</details>

<details>
    <summary>⚠️ <b>WARN</b> Shapes languages in all GF glyphsets. <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/googlefonts.html#googlefonts-glyphsets-shape-languages">googlefonts/glyphsets/shape_languages</a></summary>
    <div>


> 
> This check uses a heuristic to determine which GF glyphsets a font supports.
> Then it checks the font for correct shaping behaviour for all languages in
> those glyphsets.
> 




> Original proposal: https://github.com/googlefonts/fontbakery/issues/4147





* ⚠️ **WARN** <p>GF_Phonetics_SinoExt glyphset:</p>
<table>
<thead>
<tr>
<th align="left">WARN messages</th>
<th align="left">Languages</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left">Auxiliary orthography codepoints:</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: Ǿ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: ǿ</td>
<td align="left">da_Latn (Danish)</td>
</tr>
<tr>
<td align="left">Auxiliary orthography codepoints:</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: Ǧ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: Ǥ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: Ȟ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: Ǩ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: Ʒ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: Ǯ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: ǧ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: ǥ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: ȟ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: ǩ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: ʒ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: ǯ</td>
<td align="left">fi_Latn (Finnish)</td>
</tr>
<tr>
<td align="left">Auxiliary orthography codepoints:</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: Ǔ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: ǔ</td>
<td align="left">fr_Latn (French)</td>
</tr>
<tr>
<td align="left">Auxiliary orthography codepoints:</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: Ẽ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: ẽ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0301 to uni0104 when shaping the text 'Ą́'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0303 to uni0104 when shaping the text 'Ą̃'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0301 to uni0118 when shaping the text 'Ę́'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0303 to uni0118 when shaping the text 'Ę̃'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0301 to uni0116 when shaping the text 'Ė́'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0303 to uni0116 when shaping the text 'Ė̃'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0301 to uni0130 when shaping the text 'İ́'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0301 to uni0130 when shaping the text 'İ́'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0300 to uni0130 when shaping the text 'İ̀'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0300 to uni0130 when shaping the text 'İ̀'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0303 to uni0130 when shaping the text 'İ̃'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0303 to uni0130 when shaping the text 'İ̃'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0301 to uni012E when shaping the text 'Į́'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0307 to uni012E when shaping the text 'Į̇́'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0303 to uni012E when shaping the text 'Į̃'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0307 to uni012E when shaping the text 'Į̇̃'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0301 to uni0172 when shaping the text 'Ų́'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0303 to uni0172 when shaping the text 'Ų̃'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0301 to uni016A when shaping the text 'Ū́'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0303 to uni016A when shaping the text 'Ū̃'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0301 to uni0105 when shaping the text 'ą́'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0303 to uni0105 when shaping the text 'ą̃'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0301 to uni0119 when shaping the text 'ę́'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0303 to uni0119 when shaping the text 'ę̃'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0301 to uni0117 when shaping the text 'ė́'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0303 to uni0117 when shaping the text 'ė̃'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0301 to uni012F when shaping the text 'į́'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0307 to uni012F when shaping the text 'į̇́'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0303 to uni012F when shaping the text 'į̃'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0307 to uni012F when shaping the text 'į̇̃'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0301 to uni0173 when shaping the text 'ų́'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0303 to uni0173 when shaping the text 'ų̃'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0301 to uni016B when shaping the text 'ū́'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0303 to uni016B when shaping the text 'ū̃'</td>
<td align="left">lt_Latn (Lithuanian)</td>
</tr>
<tr>
<td align="left">Auxiliary orthography codepoints:</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: Ǎ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: ǎ</td>
<td align="left">nb_Latn (Norwegian Bokmål)</td>
</tr>
</tbody>
</table>
 [code: warning-language-shaping]



</div>
</details>

<details>
    <summary>⚠️ <b>WARN</b> Ensure soft_dotted characters lose their dot when combined with marks that replace the dot. <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/universal.html#soft-dotted">soft_dotted</a></summary>
    <div>


> 
> An accent placed on characters with a "soft dot", like i or j, causes
> the dot to disappear.
> An explicit dot above can be added where required.
> See "Diacritics on i and j" in Section 7.1, "Latin" in The Unicode Standard.
> 
> Characters with the Soft_Dotted property are listed in
> https://www.unicode.org/Public/UCD/latest/ucd/PropList.txt
> 
> See also:
> https://googlefonts.github.io/gf-guide/diacritics.html#soft-dotted-glyphs
> 




> Original proposal: https://github.com/fonttools/fontbakery/issues/4059





* ⚠️ **WARN** <p>The dot of soft dotted characters used in orthographies <em>must</em> disappear in the following strings: i̊ i̋ i̍ i̐ i̓ i᷆ i᷇ j̀ j́ j̃ j̄ j̈ j̑ į̀ į́ į̂ į̃ į̄ į̌</p>
<p>The dot of soft dotted characters <em>should</em> disappear in other cases, for example: i̅ i̇ ỉ ǐ i̎ ȉ ȋ i̒ i̔ i̽ i̾ i̿ i͂ i͆ i͊ i͋ i͌ i͐ i͑ i͒</p>
 [code: soft-dotted]



</div>
</details>

<details>
    <summary>⚠️ <b>WARN</b> Do any segments have colinear vectors? <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/universal.html#outline-colinear-vectors">outline_colinear_vectors</a></summary>
    <div>


> 
> This check looks for consecutive line segments which have the same angle. This
> normally happens if an outline point has been added by accident.
> 
> This check is not run for variable fonts, as they may legitimately have
> colinear vectors.
> 




> Original proposal: https://github.com/fonttools/fontbakery/pull/3088





* ⚠️ **WARN** <p>The following glyphs have colinear vectors:</p>
<pre><code>* uni0042 (U+0042): L&lt;&lt;743.0,-6.0&gt;--&lt;315.0,0.0&gt;&gt; -&gt; L&lt;&lt;315.0,0.0&gt;--&lt;59.0,0.0&gt;&gt;

* uni0044 (U+0044): L&lt;&lt;709.0,-4.0&gt;--&lt;231.0,0.0&gt;&gt; -&gt; L&lt;&lt;231.0,0.0&gt;--&lt;59.0,0.0&gt;&gt;

* uni00D0 (U+00D0): L&lt;&lt;733.0,-4.0&gt;--&lt;231.0,0.0&gt;&gt; -&gt; L&lt;&lt;231.0,0.0&gt;--&lt;59.0,0.0&gt;&gt;

* uni010E (U+010E): L&lt;&lt;709.0,-4.0&gt;--&lt;231.0,0.0&gt;&gt; -&gt; L&lt;&lt;231.0,0.0&gt;--&lt;59.0,0.0&gt;&gt;

* uni0110 (U+0110): L&lt;&lt;733.0,-4.0&gt;--&lt;231.0,0.0&gt;&gt; -&gt; L&lt;&lt;231.0,0.0&gt;--&lt;59.0,0.0&gt;&gt;

* uni0152 (U+0152): L&lt;&lt;739.0,1348.0&gt;--&lt;1012.0,1341.0&gt;&gt; -&gt; L&lt;&lt;1012.0,1341.0&gt;--&lt;1634.0,1341.0&gt;&gt;

* uni0392 (U+0392): L&lt;&lt;743.0,-6.0&gt;--&lt;315.0,0.0&gt;&gt; -&gt; L&lt;&lt;315.0,0.0&gt;--&lt;59.0,0.0&gt;&gt;

* uni03BE (U+03BE): L&lt;&lt;140.0,1423.0&gt;--&lt;224.0,1423.0&gt;&gt; -&gt; L&lt;&lt;224.0,1423.0&gt;--&lt;330.0,1423.0&gt;&gt;

* uni03BE (U+03BE): L&lt;&lt;767.0,707.0&gt;--&lt;735.0,707.0&gt;&gt; -&gt; L&lt;&lt;735.0,707.0&gt;--&lt;586.0,720.0&gt;&gt;

* uni03E3 (U+03E3): L&lt;&lt;276.0,910.0&gt;--&lt;307.0,878.0&gt;&gt; -&gt; L&lt;&lt;307.0,878.0&gt;--&lt;344.0,840.0&gt;&gt;

* uni03E3 (U+03E3): L&lt;&lt;951.0,840.0&gt;--&lt;984.0,880.0&gt;&gt; -&gt; L&lt;&lt;984.0,880.0&gt;--&lt;1011.0,915.0&gt;&gt;

* uni03E3.ja: L&lt;&lt;276.0,910.0&gt;--&lt;307.0,878.0&gt;&gt; -&gt; L&lt;&lt;307.0,878.0&gt;--&lt;344.0,840.0&gt;&gt;

* uni03E3.ja: L&lt;&lt;951.0,840.0&gt;--&lt;984.0,880.0&gt;&gt; -&gt; L&lt;&lt;984.0,880.0&gt;--&lt;1011.0,915.0&gt;&gt;

* uni03E3.jd: L&lt;&lt;276.0,910.0&gt;--&lt;307.0,878.0&gt;&gt; -&gt; L&lt;&lt;307.0,878.0&gt;--&lt;344.0,840.0&gt;&gt;

* uni03E3.jd: L&lt;&lt;951.0,840.0&gt;--&lt;984.0,880.0&gt;&gt; -&gt; L&lt;&lt;984.0,880.0&gt;--&lt;1011.0,915.0&gt;&gt;

* uni03E3.jm: L&lt;&lt;276.0,910.0&gt;--&lt;307.0,878.0&gt;&gt; -&gt; L&lt;&lt;307.0,878.0&gt;--&lt;344.0,840.0&gt;&gt;

* uni03E3.jm: L&lt;&lt;951.0,840.0&gt;--&lt;984.0,880.0&gt;&gt; -&gt; L&lt;&lt;984.0,880.0&gt;--&lt;1011.0,915.0&gt;&gt;

* uni03E3.ov2: L&lt;&lt;276.0,910.0&gt;--&lt;307.0,878.0&gt;&gt; -&gt; L&lt;&lt;307.0,878.0&gt;--&lt;344.0,840.0&gt;&gt;

* uni03E3.ov2: L&lt;&lt;951.0,840.0&gt;--&lt;984.0,880.0&gt;&gt; -&gt; L&lt;&lt;984.0,880.0&gt;--&lt;1011.0,915.0&gt;&gt;

* uni03E3.ov3: L&lt;&lt;276.0,910.0&gt;--&lt;307.0,878.0&gt;&gt; -&gt; L&lt;&lt;307.0,878.0&gt;--&lt;344.0,840.0&gt;&gt;

* uni03E3.ov3: L&lt;&lt;951.0,840.0&gt;--&lt;984.0,880.0&gt;&gt; -&gt; L&lt;&lt;984.0,880.0&gt;--&lt;1011.0,915.0&gt;&gt;

* uni03E3.ov: L&lt;&lt;276.0,910.0&gt;--&lt;307.0,878.0&gt;&gt; -&gt; L&lt;&lt;307.0,878.0&gt;--&lt;344.0,840.0&gt;&gt;

* uni03E3.ov: L&lt;&lt;951.0,840.0&gt;--&lt;984.0,880.0&gt;&gt; -&gt; L&lt;&lt;984.0,880.0&gt;--&lt;1011.0,915.0&gt;&gt;
</code></pre>
 [code: found-colinear-vectors]



</div>
</details>

<details>
    <summary>⚠️ <b>WARN</b> Check the direction of the outermost contour in each glyph <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/universal.html#outline-direction">outline_direction</a></summary>
    <div>


> 
> In TrueType fonts, the outermost contour of a glyph should be oriented
> clockwise, while the inner contours should be oriented counter-clockwise.
> Getting the path direction wrong can lead to rendering issues in some
> software.
> 




> Original proposal: https://github.com/fonttools/fontbakery/issues/2056





* ⚠️ **WARN** <p>The following glyphs have a counter-clockwise outer contour:</p>
<pre><code>* Equal_Sides_Cross has a counter-clockwise outer contour

* uni03CF (U+03CF) has a counter-clockwise outer contour

* uni2CFE (U+2CFE) has a counter-clockwise outer contour
</code></pre>
 [code: ccw-outer-contour]



</div>
</details>

<details>
    <summary>⚠️ <b>WARN</b> Do outlines contain any jaggy segments? <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/universal.html#outline-jaggy-segments">outline_jaggy_segments</a></summary>
    <div>


> 
> This check heuristically detects outline segments which form a particularly
> small angle, indicative of an outline error. This may cause false positives
> in cases such as extreme ink traps, so should be regarded as advisory and
> backed up by manual inspection.
> 




> Original proposal: https://github.com/fonttools/fontbakery/issues/3064





* ⚠️ **WARN** <p>The following glyphs have jaggy segments:</p>
<pre><code>* uni03D2 (U+03D2): B&lt;&lt;573.5,1169.5&gt;-&lt;766.0,998.0&gt;-&lt;793.0,675.0&gt;&gt;/B&lt;&lt;793.0,675.0&gt;-&lt;811.0,871.0&gt;-&lt;881.0,1027.5&gt;&gt; = 10.025460525281167

* uni03D3 (U+03D3): B&lt;&lt;877.5,1169.5&gt;-&lt;1070.0,998.0&gt;-&lt;1097.0,675.0&gt;&gt;/B&lt;&lt;1097.0,675.0&gt;-&lt;1115.0,871.0&gt;-&lt;1185.0,1027.5&gt;&gt; = 10.025460525281167

* uni03D4 (U+03D4): B&lt;&lt;573.5,1169.5&gt;-&lt;766.0,998.0&gt;-&lt;793.0,675.0&gt;&gt;/B&lt;&lt;793.0,675.0&gt;-&lt;811.0,871.0&gt;-&lt;881.0,1027.5&gt;&gt; = 10.025460525281167
</code></pre>
 [code: found-jaggy-segments]



</div>
</details>

<details>
    <summary>⚠️ <b>WARN</b> Do outlines contain any semi-vertical or semi-horizontal lines? <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/universal.html#outline-semi-vertical">outline_semi_vertical</a></summary>
    <div>


> 
> This check detects line segments which are nearly, but not quite, exactly
> horizontal or vertical. Sometimes such lines are created by design, but often
> they are indicative of a design error.
> 
> This check is disabled for italic styles, which often contain nearly-upright
> lines.
> 




> Original proposal: https://github.com/fonttools/fontbakery/pull/3088





* ⚠️ **WARN** <p>The following glyphs have semi-vertical/semi-horizontal lines:</p>
<pre><code>* uni0044 (U+0044): L&lt;&lt;709.0,-4.0&gt;--&lt;231.0,0.0&gt;&gt;

* uni00B6 (U+00B6): L&lt;&lt;453.0,-258.0&gt;--&lt;455.0,565.0&gt;&gt;

* uni00D0 (U+00D0): L&lt;&lt;733.0,-4.0&gt;--&lt;231.0,0.0&gt;&gt;

* uni010E (U+010E): L&lt;&lt;709.0,-4.0&gt;--&lt;231.0,0.0&gt;&gt;

* uni0110 (U+0110): L&lt;&lt;733.0,-4.0&gt;--&lt;231.0,0.0&gt;&gt;

* uni03AD (U+03AD): L&lt;&lt;773.0,929.0&gt;--&lt;772.0,733.0&gt;&gt;

* uni03B5 (U+03B5): L&lt;&lt;773.0,929.0&gt;--&lt;772.0,733.0&gt;&gt;

* uni03E4 (U+03E4): L&lt;&lt;829.0,92.0&gt;--&lt;830.0,704.0&gt;&gt;

* uni03E4.ja: L&lt;&lt;829.0,92.0&gt;--&lt;830.0,704.0&gt;&gt;

* uni03E4.jd: L&lt;&lt;829.0,92.0&gt;--&lt;830.0,704.0&gt;&gt;

* uni03E4.jm: L&lt;&lt;829.0,92.0&gt;--&lt;830.0,704.0&gt;&gt;

* uni03E4.ov2: L&lt;&lt;829.0,92.0&gt;--&lt;830.0,704.0&gt;&gt;

* uni03E4.ov3: L&lt;&lt;829.0,92.0&gt;--&lt;830.0,704.0&gt;&gt;

* uni03E4.ov: L&lt;&lt;829.0,92.0&gt;--&lt;830.0,704.0&gt;&gt;

* uni03EE (U+03EE): L&lt;&lt;870.0,1115.0&gt;--&lt;872.0,1558.0&gt;&gt;

* uni03EE.ja: L&lt;&lt;870.0,1115.0&gt;--&lt;872.0,1558.0&gt;&gt;

* uni03EE.jd: L&lt;&lt;870.0,1115.0&gt;--&lt;872.0,1558.0&gt;&gt;

* uni03EE.jm: L&lt;&lt;870.0,1115.0&gt;--&lt;872.0,1558.0&gt;&gt;

* uni03EE.ov2: L&lt;&lt;870.0,1115.0&gt;--&lt;872.0,1558.0&gt;&gt;

* uni03EE.ov3: L&lt;&lt;870.0,1115.0&gt;--&lt;872.0,1558.0&gt;&gt;

* uni03EE.ov: L&lt;&lt;870.0,1115.0&gt;--&lt;872.0,1558.0&gt;&gt;

* uni03EF (U+03EF): L&lt;&lt;714.0,1341.0&gt;--&lt;716.0,907.0&gt;&gt;

* uni03EF.ja: L&lt;&lt;714.0,1341.0&gt;--&lt;716.0,907.0&gt;&gt;

* uni03EF.jd: L&lt;&lt;714.0,1341.0&gt;--&lt;716.0,907.0&gt;&gt;

* uni03EF.jm: L&lt;&lt;714.0,1341.0&gt;--&lt;716.0,907.0&gt;&gt;

* uni03EF.ov2: L&lt;&lt;714.0,1341.0&gt;--&lt;716.0,907.0&gt;&gt;

* uni03EF.ov3: L&lt;&lt;714.0,1341.0&gt;--&lt;716.0,907.0&gt;&gt;

* uni03EF.ov: L&lt;&lt;714.0,1341.0&gt;--&lt;716.0,907.0&gt;&gt;

* uni1F10 (U+1F10): L&lt;&lt;773.0,929.0&gt;--&lt;772.0,733.0&gt;&gt;

* uni1F11 (U+1F11): L&lt;&lt;773.0,929.0&gt;--&lt;772.0,733.0&gt;&gt;

* uni1F12 (U+1F12): L&lt;&lt;773.0,929.0&gt;--&lt;772.0,733.0&gt;&gt;

* uni1F13 (U+1F13): L&lt;&lt;773.0,929.0&gt;--&lt;772.0,733.0&gt;&gt;

* uni1F14 (U+1F14): L&lt;&lt;773.0,929.0&gt;--&lt;772.0,733.0&gt;&gt;

* uni1F15 (U+1F15): L&lt;&lt;773.0,929.0&gt;--&lt;772.0,733.0&gt;&gt;

* uni1F72 (U+1F72): L&lt;&lt;773.0,929.0&gt;--&lt;772.0,733.0&gt;&gt;

* uni1F73 (U+1F73): L&lt;&lt;773.0,929.0&gt;--&lt;772.0,733.0&gt;&gt;

* uni2C82 (U+2C82): L&lt;&lt;459.0,1258.0&gt;--&lt;458.0,771.0&gt;&gt;

* uni2C82.ja: L&lt;&lt;459.0,1258.0&gt;--&lt;458.0,771.0&gt;&gt;

* uni2C82.jd: L&lt;&lt;459.0,1258.0&gt;--&lt;458.0,771.0&gt;&gt;

* uni2C82.jm: L&lt;&lt;459.0,1258.0&gt;--&lt;458.0,771.0&gt;&gt;

* uni2C82.ov2: L&lt;&lt;459.0,1258.0&gt;--&lt;458.0,771.0&gt;&gt;

* uni2C82.ov3: L&lt;&lt;459.0,1258.0&gt;--&lt;458.0,771.0&gt;&gt;

* uni2C82.ov: L&lt;&lt;459.0,1258.0&gt;--&lt;458.0,771.0&gt;&gt;

* uni2C90 (U+2C90): L&lt;&lt;358.0,750.0&gt;--&lt;793.0,748.0&gt;&gt;

* uni2C90.ja: L&lt;&lt;358.0,750.0&gt;--&lt;793.0,748.0&gt;&gt;

* uni2C90.jd: L&lt;&lt;358.0,750.0&gt;--&lt;793.0,748.0&gt;&gt;

* uni2C90.jm: L&lt;&lt;358.0,750.0&gt;--&lt;793.0,748.0&gt;&gt;

* uni2C90.ov2: L&lt;&lt;358.0,750.0&gt;--&lt;793.0,748.0&gt;&gt;

* uni2C90.ov3: L&lt;&lt;358.0,750.0&gt;--&lt;793.0,748.0&gt;&gt;

* uni2C90.ov: L&lt;&lt;358.0,750.0&gt;--&lt;793.0,748.0&gt;&gt;

* uni2CA7 (U+2CA7): L&lt;&lt;501.0,276.0&gt;--&lt;502.0,803.0&gt;&gt;

* uni2CA7.ja: L&lt;&lt;501.0,276.0&gt;--&lt;502.0,803.0&gt;&gt;

* uni2CA7.jd: L&lt;&lt;501.0,276.0&gt;--&lt;502.0,803.0&gt;&gt;

* uni2CA7.jm: L&lt;&lt;501.0,276.0&gt;--&lt;502.0,803.0&gt;&gt;

* uni2CA7.ov2: L&lt;&lt;501.0,276.0&gt;--&lt;502.0,803.0&gt;&gt;

* uni2CA7.ov3: L&lt;&lt;501.0,276.0&gt;--&lt;502.0,803.0&gt;&gt;

* uni2CA7.ov: L&lt;&lt;501.0,276.0&gt;--&lt;502.0,803.0&gt;&gt;
</code></pre>
 [code: found-semi-vertical]



</div>
</details>

<details>
    <summary>⚠️ <b>WARN</b> Checking OS/2 achVendID. <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/googlefonts.html#googlefonts-vendor-id">googlefonts/vendor_id</a></summary>
    <div>


> 
> Microsoft keeps a list of font vendors and their respective contact info. This
> list is updated regularly and is indexed by a 4-char "Vendor ID" which is
> stored in the achVendID field of the OS/2 table.
> 
> Registering your ID is not mandatory, but it is a good practice since some
> applications may display the type designer / type foundry contact info on some
> dialog and also because that info will be visible on Microsoft's website:
> 
> https://docs.microsoft.com/en-us/typography/vendors/
> 
> This check verifies whether or not a given font's vendor ID is registered in
> that list or if it has some of the default values used by the most common
> font editors.
> 
> Each new FontBakery release includes a cached copy of that list of vendor IDs.
> If you registered recently, you're safe to ignore warnings emitted by this
> check, since your ID will soon be included in one of our upcoming releases.
> 




> Original proposal: https://github.com/fonttools/fontbakery/issues/3943
> See also: https://github.com/fonttools/fontbakery/issues/4829





* ⚠️ **WARN** <p>OS/2 VendorID value 'TSGL' is not yet recognized. If you registered it recently, then it's safe to ignore this warning message. Otherwise, you should set it to your own unique 4 character code, and register it with Microsoft at <a href="https://www.microsoft.com/typography/links/vendorlist.aspx">https://www.microsoft.com/typography/links/vendorlist.aspx</a></p>
 [code: unknown]



</div>
</details>
</div>
</details>

<details><summary>[2] METADATA.pb</summary>
<div>
<details>
    <summary>🔥 <b>FAIL</b> DESCRIPTION.en_us.html must have more than 200 bytes. <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/googlefonts.html#googlefonts-description-min-length">googlefonts/description/min_length</a></summary>
    <div>


> 
> The DESCRIPTION.en_us.html file is intended to provide a brief overview of
> the font family. It should be long enough to be useful to users, but not so
> long that it becomes overwhelming.
> 
> We chose 200 bytes as a minimum length because it suggests that someone has
> taken the time to write "something sensible" about the font.
> 




> Original proposal: https://github.com/fonttools/fontbakery/issues/4829





* 🔥 **FAIL** <p>DESCRIPTION.en_us.html must have size larger than 200 bytes.</p>
 [code: too-short]



</div>
</details>

<details>
    <summary>⚠️ <b>WARN</b> DESCRIPTION.en_us.html should end in a linebreak. <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/googlefonts.html#googlefonts-description-eof-linebreak">googlefonts/description/eof_linebreak</a></summary>
    <div>


> 
> Some older text-handling tools sometimes misbehave if the last line of data
> in a text file is not terminated with a newline character (also known as '\n').
> 
> We know that this is a very small detail, but for the sake of keeping all
> DESCRIPTION.en_us.html files uniformly formatted throughout the GFonts
> collection, we chose to adopt the practice of placing this final linebreak
> character on them.
> 




> Original proposal: https://github.com/fonttools/fontbakery/issues/2879





* ⚠️ **WARN** <p>The last characther on DESCRIPTION.en_us.html is not a line-break. Please add it.</p>
 [code: missing-eof-linebreak]



</div>
</details>
</div>
</details>




### Summary

| 💥 ERROR | ☠ FATAL | 🔥 FAIL | ⚠️ WARN | ⏩ SKIP | ℹ️ INFO | ✅ PASS | 🔎 DEBUG | 
| ---|---|---|---|---|---|---|---|
| 6 | 0 | 3 | 21 | 60 | 8 | 139 | 0 | 
| 3% | 0% | 1% | 9% | 25% | 3% | 59% | 0% | 



**Note:** The following loglevels were omitted in this report:


* SKIP
* INFO
* PASS
* DEBUG
