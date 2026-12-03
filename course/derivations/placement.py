"""Fine placement when one lesson section discusses several distinct results.

Other sections put the bound cards after each consecutive display-formula group,
or after the final paragraph if the result is stated in prose.
"""
INLINE_PLACEMENTS={
 ('17-superconductivity',1):[
  ('paragraph',0,['cooper']),
  ('formula',0,['bcs']),
  ('paragraph',1,['bcs-integral']),
 ],
 ('20-topology',3):[
  ('formula',0,['berry','hall']),
  ('formula',1,['landaulevels']),
 ],
 ('35-chern-models',2):[
  ('paragraph',0,['curvature']),
  ('paragraph',1,['edge']),
 ],
}
