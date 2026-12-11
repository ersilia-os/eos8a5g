# Model pretrained parameters

`zinc-instock.bloom.gz`: the ZINC20 in-stock Bloom filter (9,227,726 molecules, false-positive rate 0.0003) that molbloom 2.3.4 downloads on first use, from the URL in molbloom's `_filter_urls["zinc-instock"]`. Shipped here so the model makes no download at run time; gzipped to stay under GitHub's 100 MiB file limit.

| file | bytes | sha256 |
|---|---|---|
| zinc-instock.bloom (decompressed at run time) | 104857618 | 40c9c0bc7ad8f121733f48b0dc1835bcddb1d783cea0b9a09ec3e9bf11d497c6 |
| zinc-instock.bloom.gz | 70064424 | 2c5265716e590538d6f54c6144bce917c11493a3ebacb020ce35416488ef24f6 |
