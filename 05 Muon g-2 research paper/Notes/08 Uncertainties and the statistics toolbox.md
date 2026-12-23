---
tags: [g-2, research-paper]
---

## Units: ppm, ppb and $10^{-12}$

1 ppm $=10^{-6}$ and 1 ppb $=10^{-9}$ *relative*. The abstract quotes absolute uncertainties in units of $10^{-12}$: $139\,\mathrm{ppb}\times a_\mu=139\times10^{-9}\times1.1659\times10^{-3}=162\times10^{-12}$. Do not mix the two.

## Reading the tables (watch the offsets)

Table II lists $\omega_a/2\pi-229\,077$ Hz, $\tilde\omega'_p/2\pi-61\,790\,900$ Hz and $\mathcal R'_\mu\times10^{11}-370\,730\,000$. Table III lists $a_\mu\times10^{12}-1\,165\,900\,000$ with (stat)(syst)(external) errors, in $10^{-12}$ and in ppb. Always add the offset back before computing.

## The five tools

|                    |                                                                                                                                                                                               |
|:-------------------|:----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Independent errors | add in quadrature: $\sigma=\sqrt{\sigma_1^2+\sigma_2^2+\dots}$. Run-4/5/6: $\sqrt{114^2+76^2+23^2}=139$ ppb; the 76 is itself the quadrature sum of Table I's systematic column.              |
| Statistical error  | $\propto1/\sqrt N$. Run-2/3: 201 ppb from $70.9\times10^9$ positrons; Run-4/5/6: $201\sqrt{70.9/222.2}=113.5\approx114$ ppb. Halving it needs $4\times$ the data.                             |
| Weighted mean      | $\bar a=\sum w_ia_i/\sum w_i$, $w_i=1/\sigma_i^2$, $\sigma_{\bar a}=1/\sqrt{\sum w_i}$. Four datasets of Table III $\to20\,709(133)$; paper $20\,710(133)$.                                   |
| $\chi^2$ test      | $\chi^2=\sum((a_i-\bar a)/\sigma_i)^2$; expected value $\approx$ number of degrees of freedom. Four datasets: $\chi^2=0.96$ for 3 d.o.f., probability 80%: consistent.                        |
| Correlated errors  | when combining Run-1 to Run-6 the systematics are "fully correlated" (same apparatus), so they do not shrink; only the statistical part averages down. Run-1–6: (98)(78)(23) ppb, total 127. |

## The world average and BNL's weight (worked)

Ref. \[43\]: $\mathcal R'_\mu(\text{BNL})=0.003\,707\,301\,54$ with errors $(172)(102)\times10^{-11}$, i.e. $\sqrt{172^2+102^2}=200\times10^{-11}$, which is 539 ppb. With Eq. (2): $a_\mu(\text{BNL})=1\,165\,920\,912(629)\times10^{-12}$. Combine with Fermilab's $1\,165\,920\,705(148)$: 
$$
w_{\text{BNL}}=\frac{1/629^2}{1/629^2+1/148^2}=5.2\%,\qquad \bar a=1\,165\,920\,716(144)\times10^{-12}.
$$
 The paper: 5.1% and $1\,165\,920\,715(145)$. The "fourfold improvement" is $539/127\approx4.2$.

---
[[07 Putting it together - Eqs. (1) and (2) and the corrections|← previous]]  ·  [[Muon g-2 paper from zero|Index]]  ·  [[09 The result and what it means|next →]]
