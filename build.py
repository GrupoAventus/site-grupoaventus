s=open('src/template.html').read()
wolf=open('src/wolf.txt').read()
clientes=['Green Flip Flops','Unifique','i9 3D','PC Aquecedores','KNN','UniBrasil','Atitude','TBG','Gtide','Suhai Seguros','Tahiti','Delfis Fonseca','Pix Wave','Sapore & Arte','Supritônica']
track=''.join(f'<span>{c.replace("&","&amp;")}</span>' for c in clientes*2)
ic=lambda d: f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{d}</svg>'
I={'ZAP':ic('<path d="M21 11.5a8.4 8.4 0 0 1-12.4 7.4L3 21l2.1-5.4A8.4 8.4 0 1 1 21 11.5z"/>'),
 'I_CHART':ic('<path d="M3 3v18h18"/><path d="M7 15l4-4 3 3 5-6"/>'),
 'I_BRAIN':ic('<path d="M9 3a3 3 0 0 0-3 3v.5A3.5 3.5 0 0 0 4 13a3.5 3.5 0 0 0 3 5 3 3 0 0 0 5 1V4.5A1.5 1.5 0 0 0 10.5 3z"/><path d="M15 3a3 3 0 0 1 3 3v.5a3.5 3.5 0 0 1 2 6.5 3.5 3.5 0 0 1-3 5 3 3 0 0 1-5 1"/>'),
 'I_BOLT':ic('<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>'),
 'I_CHAT':ic('<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>'),
 'I_CAL':ic('<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>'),
 'I_USER':ic('<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>'),
 'I_TARGET':ic('<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>'),
 'I_SHIELD':ic('<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="M9 12l2 2 4-4"/>'),
 'I_STAR':ic('<path d="M12 2l3.1 6.3 6.9 1-5 4.9 1.2 6.8L12 17.8 5.8 21l1.2-6.8-5-4.9 6.9-1z"/>')}
s=s.replace('{{WOLF}}',wolf).replace('{{CLIENTES}}',track).replace('{{LEADS_URL}}','https://script.google.com/macros/s/AKfycbxY9bHOF1dFqvc_ijaJFfj2OdRxR-dirju7sIimqwmnQmNlbEqYi7LZUvKtUd1A2w2ygQ/exec')
for k,v in I.items(): s=s.replace('{{'+k+'}}',v)
if '.ping{' not in s: s=s.replace("@media (prefers-reduced-motion:reduce)",".ping{transform-box:fill-box;transform-origin:center;animation:ping 1.8s ease-out infinite}\n@keyframes ping{from{transform:scale(.5);opacity:1}to{transform:scale(2.2);opacity:0}}\n@media (prefers-reduced-motion:reduce)")
assert '{{' not in s
open('public/index.html','w').write(s); print(len(s))
