"""One-driver count on 12/17 and 12/18 by the 12/14 frame's flags (bank KRE <= -0.10; credit HY OAS >= +2bp, else HYG <= -0.10; AI two of three <= -0.10 and mean <= -0.10)."""
ks = {"12/17": dict(KRE=1.30, AI=None, HY=-18), "12/18": dict(KRE=-0.228, AI=[0.375, 0.498, 1.575], HY=None)}
a = ks["12/18"]["AI"]; print("12/18 bank flag", -0.228 <= -0.10, "| AI flag", sum(x <= -.10 for x in a) >= 2 and sum(a)/3 <= -.10, "=> together is False whatever HY prints; count 4 of 15 through 12/18")
