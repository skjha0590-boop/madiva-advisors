# MADIVA GST Utility Centre: HSN/SAC search, rate finder, GSTIN and PAN pages, invoice generator,
# calculators, reconciliation, compliance information and data-source control.
# No %-formatting is used in this module. All tools run in the visitor's browser; nothing is sent to a server.
import os, json

VER = '20261217'
HEAD = ('<link rel="stylesheet" href="assets/toolkit.css?v=20261216"><link rel="stylesheet" href="assets/gstcentre.css?v=' + VER + '">')

PORTAL_HSN = 'https://services.gst.gov.in/services/searchhsnsac'
PORTAL_TXP = 'https://services.gst.gov.in/services/quicklinks/searchtxp'

# --------------------------------------------------------------------------- reference data
STATES = [('01', 'Jammu and Kashmir'), ('02', 'Himachal Pradesh'), ('03', 'Punjab'), ('04', 'Chandigarh'), ('05', 'Uttarakhand'),
          ('06', 'Haryana'), ('07', 'Delhi'), ('08', 'Rajasthan'), ('09', 'Uttar Pradesh'), ('10', 'Bihar'), ('11', 'Sikkim'),
          ('12', 'Arunachal Pradesh'), ('13', 'Nagaland'), ('14', 'Manipur'), ('15', 'Mizoram'), ('16', 'Tripura'), ('17', 'Meghalaya'),
          ('18', 'Assam'), ('19', 'West Bengal'), ('20', 'Jharkhand'), ('21', 'Odisha'), ('22', 'Chhattisgarh'), ('23', 'Madhya Pradesh'),
          ('24', 'Gujarat'), ('26', 'Dadra and Nagar Haveli and Daman and Diu'), ('27', 'Maharashtra'), ('29', 'Karnataka'), ('30', 'Goa'),
          ('31', 'Lakshadweep'), ('32', 'Kerala'), ('33', 'Tamil Nadu'), ('34', 'Puducherry'), ('35', 'Andaman and Nicobar Islands'),
          ('36', 'Telangana'), ('37', 'Andhra Pradesh'), ('38', 'Ladakh'), ('97', 'Other Territory'), ('99', 'Centre Jurisdiction')]

HSN_CH = [
 ('01', 'Live animals'), ('02', 'Meat and edible meat offal'), ('03', 'Fish and crustaceans, molluscs and other aquatic invertebrates'),
 ('04', 'Dairy produce; birds\' eggs; natural honey; edible products of animal origin'), ('05', 'Products of animal origin, not elsewhere specified'),
 ('06', 'Live trees and other plants; bulbs, roots; cut flowers and ornamental foliage'), ('07', 'Edible vegetables and certain roots and tubers'),
 ('08', 'Edible fruit and nuts; peel of citrus fruit or melons'), ('09', 'Coffee, tea, mate and spices'), ('10', 'Cereals'),
 ('11', 'Products of the milling industry; malt; starches; inulin; wheat gluten'), ('12', 'Oil seeds and oleaginous fruits; miscellaneous grains, seeds and fruit; industrial or medicinal plants; straw and fodder'),
 ('13', 'Lac; gums, resins and other vegetable saps and extracts'), ('14', 'Vegetable plaiting materials; vegetable products not elsewhere specified'),
 ('15', 'Animal or vegetable fats and oils and their cleavage products; prepared edible fats; animal or vegetable waxes'),
 ('16', 'Preparations of meat, of fish or of crustaceans, molluscs or other aquatic invertebrates'), ('17', 'Sugars and sugar confectionery'),
 ('18', 'Cocoa and cocoa preparations'), ('19', 'Preparations of cereals, flour, starch or milk; pastrycooks\' products'),
 ('20', 'Preparations of vegetables, fruit, nuts or other parts of plants'), ('21', 'Miscellaneous edible preparations'),
 ('22', 'Beverages, spirits and vinegar'), ('23', 'Residues and waste from the food industries; prepared animal fodder'),
 ('24', 'Tobacco and manufactured tobacco substitutes'), ('25', 'Salt; sulphur; earths and stone; plastering materials, lime and cement'),
 ('26', 'Ores, slag and ash'), ('27', 'Mineral fuels, mineral oils and products of their distillation; bituminous substances; mineral waxes'),
 ('28', 'Inorganic chemicals; organic or inorganic compounds of precious metals, of rare-earth metals, of radioactive elements or of isotopes'),
 ('29', 'Organic chemicals'), ('30', 'Pharmaceutical products'), ('31', 'Fertilisers'),
 ('32', 'Tanning or dyeing extracts; tannins and their derivatives; dyes, pigments and other colouring matter; paints and varnishes; putty and other mastics; inks'),
 ('33', 'Essential oils and resinoids; perfumery, cosmetic or toilet preparations'),
 ('34', 'Soap, organic surface-active agents, washing preparations, lubricating preparations, artificial waxes, prepared waxes, polishing or scouring preparations, candles and similar articles, modelling pastes, dental waxes and dental preparations with a basis of plaster'),
 ('35', 'Albuminoidal substances; modified starches; glues; enzymes'), ('36', 'Explosives; pyrotechnic products; matches; pyrophoric alloys; certain combustible preparations'),
 ('37', 'Photographic or cinematographic goods'), ('38', 'Miscellaneous chemical products'), ('39', 'Plastics and articles thereof'),
 ('40', 'Rubber and articles thereof'), ('41', 'Raw hides and skins (other than furskins) and leather'),
 ('42', 'Articles of leather; saddlery and harness; travel goods, handbags and similar containers; articles of animal gut (other than silk-worm gut)'),
 ('43', 'Furskins and artificial fur; manufactures thereof'), ('44', 'Wood and articles of wood; wood charcoal'), ('45', 'Cork and articles of cork'),
 ('46', 'Manufactures of straw, of esparto or of other plaiting materials; basketware and wickerwork'),
 ('47', 'Pulp of wood or of other fibrous cellulosic material; recovered (waste and scrap) paper or paperboard'),
 ('48', 'Paper and paperboard; articles of paper pulp, of paper or of paperboard'), ('49', 'Printed books, newspapers, pictures and other products of the printing industry; manuscripts, typescripts and plans'),
 ('50', 'Silk'), ('51', 'Wool, fine or coarse animal hair; horsehair yarn and woven fabric'), ('52', 'Cotton'), ('53', 'Other vegetable textile fibres; paper yarn and woven fabrics of paper yarn'),
 ('54', 'Man-made filaments; strip and the like of man-made textile materials'), ('55', 'Man-made staple fibres'),
 ('56', 'Wadding, felt and nonwovens; special yarns, twine, cordage, ropes and cables and articles thereof'), ('57', 'Carpets and other textile floor coverings'),
 ('58', 'Special woven fabrics; tufted textile fabrics; lace; tapestries; trimmings; embroidery'), ('59', 'Impregnated, coated, covered or laminated textile fabrics; textile articles of a kind suitable for industrial use'),
 ('60', 'Knitted or crocheted fabrics'), ('61', 'Articles of apparel and clothing accessories, knitted or crocheted'), ('62', 'Articles of apparel and clothing accessories, not knitted or crocheted'),
 ('63', 'Other made-up textile articles; sets; worn clothing and worn textile articles; rags'), ('64', 'Footwear, gaiters and the like; parts of such articles'),
 ('65', 'Headgear and parts thereof'), ('66', 'Umbrellas, sun umbrellas, walking-sticks, seat-sticks, whips, riding-crops and parts thereof'),
 ('67', 'Prepared feathers and down and articles made of feathers or of down; artificial flowers; articles of human hair'),
 ('68', 'Articles of stone, plaster, cement, asbestos, mica or similar materials'), ('69', 'Ceramic products'), ('70', 'Glass and glassware'),
 ('71', 'Natural or cultured pearls, precious or semi-precious stones, precious metals, metals clad with precious metal, and articles thereof; imitation jewellery; coin'),
 ('72', 'Iron and steel'), ('73', 'Articles of iron or steel'), ('74', 'Copper and articles thereof'), ('75', 'Nickel and articles thereof'), ('76', 'Aluminium and articles thereof'),
 ('78', 'Lead and articles thereof'), ('79', 'Zinc and articles thereof'), ('80', 'Tin and articles thereof'), ('81', 'Other base metals; cermets; articles thereof'),
 ('82', 'Tools, implements, cutlery, spoons and forks, of base metal; parts thereof of base metal'), ('83', 'Miscellaneous articles of base metal'),
 ('84', 'Nuclear reactors, boilers, machinery and mechanical appliances; parts thereof'),
 ('85', 'Electrical machinery and equipment and parts thereof; sound recorders and reproducers, television image and sound recorders and reproducers, and parts and accessories of such articles'),
 ('86', 'Railway or tramway locomotives, rolling stock and parts thereof; railway or tramway track fixtures and fittings and parts thereof; mechanical (including electro-mechanical) traffic signalling equipment of all kinds'),
 ('87', 'Vehicles other than railway or tramway rolling stock, and parts and accessories thereof'), ('88', 'Aircraft, spacecraft, and parts thereof'), ('89', 'Ships, boats and floating structures'),
 ('90', 'Optical, photographic, cinematographic, measuring, checking, precision, medical or surgical instruments and apparatus; parts and accessories thereof'),
 ('91', 'Clocks and watches and parts thereof'), ('92', 'Musical instruments; parts and accessories of such articles'), ('93', 'Arms and ammunition; parts and accessories thereof'),
 ('94', 'Furniture; bedding, mattresses, mattress supports, cushions and similar stuffed furnishings; lamps and lighting fittings, not elsewhere specified or included; illuminated signs, illuminated name-plates and the like; prefabricated buildings'),
 ('95', 'Toys, games and sports requisites; parts and accessories thereof'), ('96', 'Miscellaneous manufactured articles'), ('97', 'Works of art, collectors\' pieces and antiques'),
 ('98', 'Project imports, laboratory chemicals, passenger baggage, personal importations by air and post, ship stores (customs tariff section XXI)'),
]

SAC_H = [
 ('9954', 'Construction services'), ('9961', 'Services in wholesale trade'), ('9962', 'Services in retail trade'),
 ('9963', 'Accommodation, food and beverage services'), ('9964', 'Passenger transport services'), ('9965', 'Goods transport services'),
 ('9966', 'Rental services of transport vehicles with or without operators'), ('9967', 'Supporting services in transport'),
 ('9968', 'Postal and courier services'), ('9969', 'Electricity, gas, water and other distribution services'),
 ('9971', 'Financial and related services'), ('9972', 'Real estate services'), ('9973', 'Leasing or rental services with or without operator'),
 ('9981', 'Research and development services'), ('9982', 'Legal and accounting services'),
 ('9983', 'Other professional, technical and business services'), ('9984', 'Telecommunications, broadcasting and information supply services'),
 ('9985', 'Support services'), ('9986', 'Support services to agriculture, hunting, forestry, fishing, mining and utilities'),
 ('9987', 'Maintenance, repair and installation (except construction) services'), ('9988', 'Manufacturing services on physical inputs (goods) owned by others'),
 ('9989', 'Other manufacturing services; publishing, printing and reproduction services; materials recovery services'),
 ('9991', 'Public administration and other services provided to the community as a whole; compulsory social security services'),
 ('9992', 'Education services'), ('9993', 'Human health and social care services'), ('9994', 'Sewage and waste collection, treatment and disposal and other environmental protection services'),
 ('9995', 'Services of membership organisations'), ('9996', 'Recreational, cultural and sporting services'), ('9997', 'Other services'),
 ('9998', 'Domestic services'), ('9999', 'Services provided by extraterritorial organisations and bodies'),
]

SOURCES = [
 ('GST Portal', 'https://www.gst.gov.in/', 'Return forms, taxpayer search, HSN/SAC search, notices and updates'),
 ('GSTN tutorials', 'https://tutorial.gst.gov.in/', 'Utilities, user manuals, offline tools, FAQs'),
 ('CBIC', 'https://www.cbic.gov.in/', 'Notifications, circulars, orders, press releases'),
 ('CBIC Tax Information Portal', 'https://taxinformation.cbic.gov.in/', 'Consolidated CGST/IGST Acts and Rules, notifications and circulars repository'),
]

OFFICIAL_LINKS = [
 ('CGST Act, 2017 and IGST Act, 2017 (CBIC)', 'https://taxinformation.cbic.gov.in/', 'Acts'),
 ('CGST Rules, 2017 (CBIC consolidated text)', 'https://taxinformation.cbic.gov.in/content/html/tax_repository/gst/rules/cgst_rules/active/chapter5/rule42_v1.00.html', 'Rules (Rule 42 shown; navigate for others)'),
 ('Central Tax notifications', 'https://taxinformation.cbic.gov.in/', 'Notifications'),
 ('Circulars (CBIC GST)', 'https://www.cbic.gov.in/', 'Circulars'),
 ('GSTR-1 / IFF user guide', 'https://tutorial.gst.gov.in/', 'Returns'),
 ('GSTR-3B user guide', 'https://tutorial.gst.gov.in/', 'Returns'),
 ('GSTR-9 and GSTR-9C (annual return)', 'https://tutorial.gst.gov.in/', 'Returns'),
 ('LUT (Form GST RFD-11)', 'https://www.gst.gov.in/', 'Exports'),
 ('E-invoice portal and IRP information', 'https://einvoice1.gst.gov.in/', 'E-invoicing'),
 ('E-way bill system', 'https://ewaybillgst.gov.in/', 'E-way bills'),
 ('Registration, amendment, cancellation and revocation', 'https://www.gst.gov.in/', 'Registration'),
]

DISC = ('This utility is a guide based on the provisions named on the page. It is not professional advice and does not replace a review of your facts. '
        'Law, rates and limits change by amendment and notification; confirm the current position on the official sources before relying on any figure. '
        'MADIVA ARTHNITI ADVISORS&trade; LLP accepts no liability for decisions taken on this output. Nothing on this page files a return or changes anything on the GST Portal.')

# --------------------------------------------------------------------------- CSS
CSS = r"""
.gx-sec{background:#F6F2E8}
.gx-wrap{display:grid;gap:22px}
.gx-card{background:#FFFDF8;border:1px solid #E3CB92;border-radius:14px;padding:22px;box-shadow:0 6px 22px rgba(10,24,48,.08);box-sizing:border-box;min-width:0}
.gx-card h2{margin:0 0 12px;font-family:Georgia,"Times New Roman",serif;color:#0A1830;font-size:21px}
.gx-card h3{margin:16px 0 8px;font-family:Georgia,serif;color:#0A1830;font-size:17px}
.gx-row{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:0 14px}
.gx-f{display:flex;flex-direction:column;gap:4px;margin:0 0 12px;min-width:0}
.gx-f label{font-weight:700;font-size:13.5px;color:#0A1830}
.gx-f input,.gx-f select,.gx-f textarea{width:100%;box-sizing:border-box;padding:9px 11px;border:1px solid #C6A15B;border-radius:8px;font:inherit;font-size:14.5px;background:#fff;color:#0A1830}
.gx-f textarea{min-height:70px;resize:vertical}
.gx-f input:focus,.gx-f select:focus,.gx-f textarea:focus{outline:2px solid #B8892B;outline-offset:1px}
.gx-f small{color:#5b6472;font-size:12px;line-height:1.4}
.gx-b{background:linear-gradient(145deg,#E3CB92,#B8892B);color:#0A1830;border:0;border-radius:8px;padding:10px 18px;font-weight:700;font-size:14.5px;cursor:pointer;text-decoration:none;display:inline-block}
.gx-b.ghost{background:transparent;border:1px solid #B8892B}
.gx-b.sm{padding:6px 11px;font-size:13px}
.gx-btns{display:flex;gap:10px;flex-wrap:wrap;margin:8px 0}
.gx-tabs{display:flex;gap:6px;flex-wrap:wrap;margin:0 0 16px}
.gx-tabs button{background:#fff;border:1px solid #C6A15B;color:#0A1830;border-radius:999px;padding:8px 14px;font-size:13.5px;font-weight:600;cursor:pointer}
.gx-tabs button[aria-selected=true]{background:#0E1F3D;color:#E3CB92;border-color:#0E1F3D}
.gx-pane[hidden]{display:none}
.gx-t{width:100%;border-collapse:collapse;font-size:14px}
.gx-t th,.gx-t td{border-bottom:1px solid #eadfc2;padding:8px 6px;text-align:left;vertical-align:top;color:#0A1830}
.gx-t th{background:#0E1F3D;color:#FFFDF8;font-weight:600;position:sticky;top:0}
.gx-t td.n,.gx-t th.n{text-align:right;white-space:nowrap}
.gx-tw{overflow:auto;max-height:520px;border:1px solid #E3CB92;border-radius:8px}
.gx-n{font-size:13px;color:#475066;line-height:1.5;margin:10px 0 0}
.gx-n.warn{background:#FFF6DD;border-left:3px solid #B8892B;padding:8px 10px}
.gx-n.bad{background:#FDECEC;border-left:3px solid #B3261E;padding:8px 10px;color:#5b0f0b}
.gx-n.ok{background:#EAF6EC;border-left:3px solid #2E7D32;padding:8px 10px;color:#12361a}
.gx-pill{display:inline-block;border-radius:999px;padding:2px 10px;font-size:12px;font-weight:700}
.gx-pill.ok{background:#E3F3E5;color:#1B5E20}.gx-pill.bad{background:#FBE3E1;color:#8E1B14}.gx-pill.warn{background:#FFF0CC;color:#7a5a00}
.gx-src{margin-top:22px;background:#0E1F3D;color:#FFFDF8;border:1px solid #B8892B;border-radius:14px;padding:20px 22px}
.gx-src h2{color:#E3CB92;font-size:18px;margin:0 0 8px;font-family:Georgia,serif}
.gx-src p,.gx-src li{font-size:14px;line-height:1.55;color:#EFE6CF}.gx-src ul{margin:6px 0 0 18px;padding:0}.gx-src a{color:#E3CB92}
.gx-hub{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:16px}
.gx-hub a{display:block;background:#FFFDF8;border:1px solid #E3CB92;border-top:3px solid #B8892B;border-radius:12px;padding:16px;text-decoration:none;color:#0A1830}
.gx-hub a b{display:block;font-family:Georgia,serif;font-size:17px;margin-bottom:4px}.gx-hub a span{font-size:13.5px;color:#475066}
.gx-two{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:22px;align-items:start}
.gx-it td input,.gx-it td select{width:100%;min-width:70px;box-sizing:border-box;padding:6px;border:1px solid #C6A15B;border-radius:6px;font:inherit;font-size:13px}
.gx-it td.dcell input{min-width:170px}
@media(max-width:860px){.gx-two{grid-template-columns:1fr}.gx-card{padding:16px 14px}}
/* invoice sheet */
#inv-sheet{overflow-x:auto;max-width:100%;box-sizing:border-box;background:#fff;color:#111;border:1px solid #0E1F3D;padding:22px;font-family:Arial,Helvetica,sans-serif;font-size:12.5px;line-height:1.45}
#inv-sheet .ih{display:flex;justify-content:space-between;gap:12px;border-bottom:3px solid #B8892B;padding-bottom:10px;margin-bottom:10px}
#inv-sheet .ih h1{font:700 20px Georgia,serif;margin:0;color:#0E1F3D}
#inv-sheet .it-title{background:#0E1F3D;color:#E3CB92;text-align:center;font-weight:700;letter-spacing:.14em;padding:6px;margin:8px 0}
#inv-sheet table{width:100%;border-collapse:collapse}
#inv-sheet th,#inv-sheet td{border:1px solid #9aa3b5;padding:4px 5px;vertical-align:top;font-size:11.5px}
#inv-sheet th{background:#EEF1F7;color:#0E1F3D}
#inv-sheet td.n{text-align:right;white-space:nowrap}
#inv-sheet .two{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:8px 0}
#inv-sheet .box{border:1px solid #9aa3b5;padding:7px}
#inv-sheet .box h4{margin:0 0 3px;font-size:11px;color:#8a6a1f;letter-spacing:.1em;text-transform:uppercase}
#inv-sheet .ifoot{display:flex;justify-content:space-between;gap:12px;margin-top:10px}
#inv-sheet .sig{text-align:right;margin-top:26px}
#inv-sheet.l2{border:2px solid #B8892B;font-family:Georgia,serif}#inv-sheet.l2 .ih{border-bottom:1px solid #B8892B}#inv-sheet.l2 .it-title{background:#B8892B;color:#0E1F3D}#inv-sheet.l2 th{background:#F3E7C4}
#inv-sheet.l3{background:#FBF8F0;border:1px solid #d9d2bf}#inv-sheet.l3 .ih{border-bottom:1px solid #0E1F3D}#inv-sheet.l3 .it-title{background:transparent;color:#0E1F3D;border-top:1px solid #0E1F3D;border-bottom:1px solid #0E1F3D}#inv-sheet.l3 th{background:transparent;border-bottom:2px solid #0E1F3D}#inv-sheet.l3 td,#inv-sheet.l3 th{border-left:0;border-right:0}

#inv-sheet .lg{max-height:54px;max-width:140px;display:block;margin-bottom:4px;object-fit:contain}#inv-sheet .qr{width:84px;height:84px;object-fit:contain;display:block;margin:0 0 4px auto}
#inv-sheet .ifoot{align-items:flex-end;break-inside:avoid;page-break-inside:avoid;margin-top:14px}#inv-sheet .ftl{font-size:10px;color:#555;max-width:55%}
#inv-sheet .sigb,.sg-prev .sigb{width:240px;min-height:120px;text-align:center;border-top:0;font-size:11px;color:#0E1F3D;break-inside:avoid;page-break-inside:avoid;margin-left:auto}
#inv-sheet .forco,.sg-prev .forco{font-weight:700;text-align:right}#inv-sheet .sigarea,.sg-prev .sigarea{position:relative;height:64px;margin:4px 0;display:flex;justify-content:flex-end;align-items:center;gap:10px}
#inv-sheet .sigimg,.sg-prev .sigimg{max-height:60px;max-width:150px;object-fit:contain}#inv-sheet .sealimg,.sg-prev .sealimg{max-height:60px;max-width:60px;object-fit:contain;opacity:.92}
#inv-sheet .siglab,.sg-prev .siglab{border-top:1px solid #0E1F3D;padding-top:3px;font-weight:700;text-align:right}#inv-sheet .signm,.sg-prev .signm,#inv-sheet .sigdt,.sg-prev .sigdt{text-align:right}#inv-sheet .signote,.sg-prev .signote{font-size:8.5px;color:#666;text-align:right}
.sg-prev{background:#fff;color:#111;border:1px dashed #B8892B;padding:10px;display:flex;justify-content:flex-end}#inv-sheet .pfoot{display:none}
#inv-sheet.l4{border:1px solid #B8892B;background:#FFFEF9;font-family:Georgia,'Times New Roman',serif;box-shadow:inset 0 0 0 4px #FFFEF9,inset 0 0 0 5px #0E1F3D}#inv-sheet.l4 .ih{border-bottom:3px double #B8892B}#inv-sheet.l4 .ih h1{color:#0E1F3D;letter-spacing:.03em}
#inv-sheet.l4 .it-title{background:linear-gradient(90deg,#0E1F3D,#1B3260 50%,#0E1F3D);color:#E3CB92;border-top:2px solid #B8892B;border-bottom:2px solid #B8892B}#inv-sheet.l4 th{background:#0E1F3D;color:#E3CB92;border-color:#0E1F3D}#inv-sheet.l4 td{border-color:#d9cfae}#inv-sheet.l4 tbody tr:nth-child(even) td{background:#FBF6E6}#inv-sheet.l4 .box{border-color:#B8892B;background:#FFFCF2}#inv-sheet.l4 .box h4{color:#0E1F3D}
@media print{
 html.gx-printing body>*:not(#gx-prt){display:none!important}
 #gx-prt{padding-right:3mm;box-sizing:border-box}#gx-prt #inv-sheet{position:static;width:100%;border:0;padding:0;overflow:visible}
 #gx-prt #inv-sheet{box-sizing:border-box;max-width:100%;font-size:10px}#gx-prt #inv-sheet th,#gx-prt #inv-sheet td{font-size:9.5px;padding:3px 4px;word-break:break-word}#gx-prt #inv-sheet td.n{white-space:normal}#gx-prt #inv-sheet .two,#gx-prt #inv-sheet .ih{max-width:100%}#gx-prt #inv-sheet table{page-break-inside:auto;max-width:100%}#gx-prt #inv-sheet tr,#gx-prt #inv-sheet .two,#gx-prt #inv-sheet .ifoot{page-break-inside:avoid}#gx-prt #inv-sheet thead{display:table-header-group}
 @page{size:A4;margin:12mm 12mm 16mm 12mm}
 #gx-prt #inv-sheet .pfoot{display:block;position:fixed;left:0;right:0;bottom:0;text-align:center;font-size:8px;color:#555;border-top:1px solid #B8892B;padding-top:2px}#gx-prt #inv-sheet.l4{box-shadow:none;border:0}#gx-prt #inv-sheet .sigimg,#gx-prt #inv-sheet .sealimg{print-color-adjust:exact;-webkit-print-color-adjust:exact}#gx-prt #inv-sheet .ifoot{page-break-before:auto}#gx-prt #inv-sheet.l4 th,#gx-prt #inv-sheet.l4 .it-title{print-color-adjust:exact;-webkit-print-color-adjust:exact}
}
"""

# --------------------------------------------------------------------------- JS library
LIB = r"""
window.GX=(function(){
 var $=function(i){return document.getElementById(i)};
 var STATES=__STATES__;
 var CHAP=__CHAP__;var SAC=__SAC__;
 function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
 function n(v){var x=parseFloat(String(v==null?'':v).replace(/[,\s]/g,''));return isFinite(x)?x:0}
 function r2(x){return Math.round((x+Number.EPSILON)*100)/100}
 function inr(x,d){d=(d==null?2:d);return '₹ '+r2(x).toLocaleString('en-IN',{minimumFractionDigits:d,maximumFractionDigits:d})}
 function num2(x){return r2(x).toLocaleString('en-IN',{minimumFractionDigits:2,maximumFractionDigits:2})}
 function stName(c){for(var i=0;i<STATES.length;i++)if(STATES[i][0]===c)return STATES[i][1];return ''}
 function stOpts(sel){return '<option value="">Select state</option>'+STATES.map(function(s){return '<option value="'+s[0]+'"'+(s[0]===sel?' selected':'')+'>'+s[0]+' - '+esc(s[1])+'</option>'}).join('')}
 // --- GSTIN checks
 var CH='0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ';
 function gstinCheck(g){g=String(g||'').trim().toUpperCase();var r={gstin:g,ok:false,errors:[],warn:[]};
  if(g.length!==15){r.errors.push('GSTIN must have 15 characters (entered '+g.length+').');return r}
  if(!/^[0-9]{2}[A-Z]{5}[0-9]{4}[A-Z][1-9A-Z]Z[0-9A-Z]$/.test(g)){r.errors.push('Format is invalid. Expected: 2-digit state code, 10-character PAN, entity number (1-9 or A-Z), letter Z, check character.')}
  r.state=g.slice(0,2);r.pan=g.slice(2,12);r.entity=g[12];r.check=g[14];
  if(!stName(r.state))r.errors.push('State code '+r.state+' is not a recognised GST state code.');
  var p=panCheck(r.pan);r.panInfo=p;if(!p.ok)r.errors.push('PAN part: '+p.msg);
  var s=0,i;for(i=0;i<14;i++){var v=CH.indexOf(g[i]);if(v<0){s=-1;break}var f=v*((i%2===0)?1:2);s+=Math.floor(f/36)+(f%36)}
  if(s>=0){var cd=CH[(36-(s%36))%36];r.expected=cd;if(cd!==g[14])r.errors.push('Check character does not match (expected '+cd+').')}
  r.ok=r.errors.length===0;return r}
 var PANT={P:'Individual',C:'Company',H:'Hindu Undivided Family',F:'Firm / LLP',A:'Association of Persons',T:'Trust',B:'Body of Individuals',L:'Local Authority',J:'Artificial Juridical Person',G:'Government'};
 function panCheck(p){p=String(p||'').trim().toUpperCase();if(!/^[A-Z]{5}[0-9]{4}[A-Z]$/.test(p))return {ok:false,msg:'PAN must be 5 letters, 4 digits and 1 letter.'};
  if(!PANT[p[3]])return {ok:false,msg:'4th character "'+p[3]+'" is not a valid taxpayer-type code.'};
  return {ok:true,type:PANT[p[3]],msg:'Valid PAN structure. Taxpayer type: '+PANT[p[3]]}}
 // --- amount in words (Indian)
 var ON=['','One','Two','Three','Four','Five','Six','Seven','Eight','Nine','Ten','Eleven','Twelve','Thirteen','Fourteen','Fifteen','Sixteen','Seventeen','Eighteen','Nineteen'];
 var TN=['','','Twenty','Thirty','Forty','Fifty','Sixty','Seventy','Eighty','Ninety'];
 function two(x){return x<20?ON[x]:TN[Math.floor(x/10)]+(x%10?' '+ON[x%10]:'')}
 function three(x){var s='';if(x>=100){s=ON[Math.floor(x/100)]+' Hundred';x%=100;if(x)s+=' '}return s+(x?two(x):'')}
 function words(amt){amt=r2(amt);var rs=Math.floor(amt),ps=Math.round((amt-rs)*100);if(rs===0&&ps===0)return 'Zero Rupees Only';
  var parts=[],c=Math.floor(rs/10000000);rs%=10000000;var l=Math.floor(rs/100000);rs%=100000;var t=Math.floor(rs/1000);rs%=1000;
  if(c)parts.push(three(c)+' Crore');if(l)parts.push(two(l)+' Lakh');if(t)parts.push(two(t)+' Thousand');if(rs)parts.push(three(rs));
  var s=(parts.join(' ')||'Zero')+' Rupees';if(ps)s+=' and '+two(ps)+' Paise';return s+' Only'}
 function fy(d){if(!d)return '';var p=d.split('-'),y=+p[0],m=+p[1];var a=m>=4?y:y-1;return a+'-'+String((a+1)%100).padStart(2,'0')}
 function store(k,v){try{if(v===undefined){var s=localStorage.getItem(k);return s?JSON.parse(s):null}localStorage.setItem(k,JSON.stringify(v))}catch(e){return null}}
 function csv(rows){return rows.map(function(r){return r.map(function(c){c=String(c==null?'':c);return /[",\n]/.test(c)?'"'+c.replace(/"/g,'""')+'"':c}).join(',')}).join('\r\n')}
 function download(name,text,mime){var b=new Blob(['﻿'+text],{type:mime||'text/csv;charset=utf-8'});var a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=name;document.body.appendChild(a);a.click();setTimeout(function(){URL.revokeObjectURL(a.href);a.remove()},500)}
 function parseCSV(t){var rows=[],row=[],f='',q=false,i,c;t=String(t).replace(/^﻿/,'');
  for(i=0;i<t.length;i++){c=t[i];if(q){if(c==='"'){if(t[i+1]==='"'){f+='"';i++}else q=false}else f+=c}
   else if(c==='"')q=true;else if(c===','){row.push(f);f=''}else if(c==='\n'||c==='\r'){if(c==='\r'&&t[i+1]==='\n')i++;row.push(f);f='';if(row.some(function(x){return x!==''}))rows.push(row);row=[]}else f+=c}
  if(f!==''||row.length){row.push(f);if(row.some(function(x){return x!==''}))rows.push(row)}return rows}
 function tabs(root){var bs=root.querySelectorAll('.gx-tabs button'),ps=root.querySelectorAll('.gx-pane');
  function show(id){bs.forEach(function(b){b.setAttribute('aria-selected',b.dataset.t===id?'true':'false')});ps.forEach(function(p){p.hidden=p.id!==id});try{history.replaceState(null,'','#'+id)}catch(e){}}
  bs.forEach(function(b){b.addEventListener('click',function(){show(b.dataset.t)})});
  var h=(location.hash||'').slice(1);show(h&&root.querySelector('#'+h)?h:bs[0].dataset.t)}
 return {$:$,esc:esc,n:n,r2:r2,inr:inr,num2:num2,STATES:STATES,CHAP:CHAP,SAC:SAC,stName:stName,stOpts:stOpts,gstinCheck:gstinCheck,panCheck:panCheck,words:words,fy:fy,store:store,csv:csv,download:download,parseCSV:parseCSV,tabs:tabs}
})();
"""


def lib_js():
    return (LIB.replace('__STATES__', json.dumps(STATES)).replace('__CHAP__', json.dumps(HSN_CH)).replace('__SAC__', json.dumps(SAC_H)))


# --------------------------------------------------------------------------- page shell
def shell(hero, cta, h1, intro, crumb, inner, js, basis_items=None, extra_basis=''):
    b = ''
    if basis_items:
        b = ('<div class="gx-src"><h2>Legal basis, sources and limits</h2><ul>' + ''.join('<li>' + x + '</li>' for x in basis_items) + '</ul>' + extra_basis +
             '<p style="margin-top:10px">' + DISC + '</p></div>')
    return (hero(h1, intro, '<a href="tools.html">Tools</a> / ' + crumb, 'resources') +
            '<main id="main"><section class="sec gx-sec"><div class="wrap">' + inner + b + '</div></section>' + cta() + '</main>' +
            '<script src="assets/gstcentre.js?v=' + VER + '"></script><script>' + js + '</script>')


def F(i, label, kind='text', val='', hint='', opts=None, ph=''):
    if kind == 'select':
        h = '<select id="' + i + '">' + ''.join('<option value="' + v + '">' + l + '</option>' for v, l in opts) + '</select>'
    elif kind == 'area':
        h = '<textarea id="' + i + '" placeholder="' + ph + '">' + val + '</textarea>'
    else:
        h = '<input id="' + i + '" type="' + kind + '" value="' + val + '" placeholder="' + ph + '" autocomplete="off">'
    return '<div class="gx-f"><label for="' + i + '">' + label + '</label>' + h + ('<small>' + hint + '</small>' if hint else '') + '</div>'


def official_btns():
    return ('<div class="gx-btns"><a class="gx-b" href="' + PORTAL_HSN + '" target="_blank" rel="noopener noreferrer">Official GST Portal: HSN/SAC search</a>'
            '<a class="gx-b ghost" href="' + PORTAL_TXP + '" target="_blank" rel="noopener noreferrer">Official GST Portal: Search taxpayer</a></div>')
