from PIL import Image, ImageDraw, ImageFont
import textwrap, os
W=2200
cols=[("Category",340),("Description",430),("Application",430),("Capabilities / technical development",500),("Examples**",500)]
rows=[
('Attack FPV drones***', 'One-way attack drones with FPV', 'Direct attacks on enemy personnel and equipment', 'Mass production at scale; improved video links and control under EW', 'TAF Industries (Kolibri); Vyriy Industries; General Chereshnya; SkyFall (Shrike)'),
('Fibre-optic FPV drones', 'One-way attack drones controlled via fibre-optic cable', 'Direct attacks; control link not susceptible to radio jamming', 'Longer spools, greater range; mass codification (231 models in 2026)', 'TAF Industries (Last Mile); General Chereshnya; 231 models codified in 2026'),
('Reconnaissance multicopters', 'Small multicopters such as the DJI Mavic and Ukrainian equivalents', 'Tactical surveillance; artillery correction; support to FPV drones', 'Frequency agility under EW; Ukrainian alternatives to DJI systems', 'DJI****; Ukrainian Mavic-class substitutes (nine codified makers)'),
('Reconnaissance fixed-wing', 'Fixed-wing surveillance systems, longer endurance than multicopters', 'Frontline and operational reconnaissance; target acquisition', 'Improved reconnaissance through frequency switching and onboard data processing', 'Skyeton (Raybird); Athlon Avia (Furia); DeViRo (Leleka-100); Ukrspecsystems (Shark, PD-2)'),
('Bomber drones', 'Reusable heavy multicopters dropping military payloads; typical example: the Vampire drone', 'Payloads dropped on enemy positions, mainly at night', 'Improved release mechanisms; night operations; self-defence against FPVs reported', 'SkyFall (Vampire); Wild Hornets (Queen Hornet); Reactive Drone (Kazhan)'),
('Interceptor drones', 'Counter-UAS drones against Shahed-type and reconnaissance drones', 'Air defence: kinetic interception of incoming strike drones', 'High speed, rapid scaling; 42 models codified in 2026', 'SkyFall (P1-SUN); Wild Hornets (Sting); General Chereshnya (Bullet); Octopus (8,000 ordered)'),
('Middle-strike UAVs', 'Fixed-wing, electric or combustion; payload >5 kg; MoD band 30–200 km, larger types reach further', 'Strikes on targets behind the front line', 'Standardisation of light/heavy/classic sub-classes; 32 models codified', 'Fire Point FP-2 (front strike, up to 700 km, 200 kg claimed); DeViRo Bulava; Ukrspecsystems RAM-2X'),
('Long-range drones', 'Long-range one-way attack drones (FP-1, An-196 Liutyi, UJ-26 Beaver)', 'Attacks on targets deep in enemy territory', 'Extended range and payload capacity; complex routing around air defences', 'Fire Point FP-1 (deep strike, up to 3,400 km claimed); Antonov An-196 Liutyi; Ukrjet UJ-26 Beaver'),
('Support drones (mother, repeater, decoy)', 'Mother drones, communications relays, decoys and aerostats/balloons', 'Extending FPV range; communications relay; saturating enemy air defence', 'Mother drones carrying FPVs; repeater carriers; decoys as separate Brave1 Market categories', 'Brave1 Market categories: mother UAV, repeater carrier, aerostat, false targets'),
('Jet-powered drone-missiles†', 'Jet-propelled one-way strike systems on the boundary between drone and cruise missile', 'Fast strikes on targets deep in enemy territory', 'Jet propulsion, higher speed; blurring of drone/missile categories', 'Peklo; Palianytsia; Bars; Ruta (Destinus, Netherlands)'),
]
F=lambda s,b=False: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if b else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
def wrap(d,text,font,width):
    words=text.split(); lines=[]; cur=''
    for w in words:
        t=(cur+' '+w).strip()
        if d.textlength(t,font=font)<=width: cur=t
        else: lines.append(cur); cur=w
    if cur: lines.append(cur)
    return lines
# measure
tmp=Image.new('RGB',(W,100),'white'); d=ImageDraw.Draw(tmp)
pad=14; lh=30
heights=[]
for r in rows:
    h=0
    for (name,cw),cell in zip(cols,r[:5]):
        h=max(h,len(wrap(d,cell,F(24,True) if name=='Category' else F(24),cw-2*pad))*lh)
    heights.append(h+2*pad)
H=150+64+sum(heights)+620
img=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(img)
d.text((30,28),'Table 1:  Ukrainian aerial drone categories and their capabilities:',font=F(40,True),fill='black')
d.text((30,82),'Overview of the aerial drone types employed (Ukraine, updated December 2026)',font=F(40,True),fill='black')
y=150; x=10
# header
for name,cw in cols:
    d.rectangle([x,y,x+cw,y+64],fill=(38,50,56),outline=(38,50,56),width=2)
    lines=wrap(d,name,F(25,True),cw-2*pad)
    for i,l in enumerate(lines): d.text((x+cw/2,y+8+i*lh),l,font=F(25,True),fill='white',anchor='ma')
    x+=cw
y+=64
for ri,(r,h) in enumerate(zip(rows,heights)):
    x=10
    for (name,cw),cell in zip(cols,r[:5]):
        if ri%2==1: d.rectangle([x,y,x+cw,y+h],fill=(245,247,248))
        d.rectangle([x,y,x+cw,y+h],outline=(120,130,135),width=2)
        tc='white' if name=='Cost' and r[6]=='high' else 'black'
        font=F(24,True) if name=='Category' else F(24)
        for i,l in enumerate(wrap(d,cell,font,cw-2*pad)):
            d.text((x+pad,y+pad+i*lh),l,font=font,fill=tc)
        x+=cw
    y+=h
notes=["*  Functional categories per the classification of the Ministry of Defence of Ukraine, expanded with categories that emerged in 2026 codification and Brave1 Market practice (fibre-optic FPV, interceptors, middle-strike, support drones). Synthesis; no single Ukrainian document lists all ten rows.",
"**  Illustrative.  ***  First Person View.  ****  Chinese manufacturer DJI long held a near-monopoly in this segment with its Mavic drone; Ukrainian Mavic-class alternatives are now codified and in production.",
"† Caveat: jet-powered drone-missiles sit on the boundary between UAV and cruise missile: CSIS classifies Peklo, Palianytsia and Bars as cruise missiles; the Dutch Ministry of Defence describes Ruta as both drone and cruise missile; Brave1 Market does not list them in its UAV catalogue; included here for completeness. FP-5 Flamingo omitted: consistently classified as a cruise missile.",
"Reference: Adapted and updated by the author from Kryzhanivska, Olena (2025), 'Drohnenkrieg in der Ukraine: Das Zusammenspiel von High- und Low-Tech', Ukraine-Analysen, no. 321, 17 November 2025, Table 1, p. 9, DOI: 10.31205/UA.321.01, https://www.bpb.de/system/files/dokument_pdf/ukraineanalysen321.pdf, itself based on DataDriven Research and Consultancy (2025), 'Game changer: yak vidkryttya eksportu vplyne na ukrayinskykh vyrobnykiv BPLA?' [How will the opening of exports affect Ukrainian UAV manufacturers?], 25 pp.",
"Update sources (accessed 29 December 2026): Ministry of Defence of Ukraine, UAV codification reporting 2026 (413 systems codified in H1 2026; 650 by September 2026, incl. 238 strike copters, 231 fibre-optic, 42 interceptors, 32 middle-strike, 9 deep-strike); Brave1 Market catalogue, https://market-brave1.delta.mil.gov.ua/katalog/ (2,801 UAV products; categories incl. mother UAV, repeater carrier, aerostat, false targets); Fire Point, FP-1/FP-2 data, https://firepoint.technology/en/uav-systems-fp-1-fp-2/ (FP-1 deep strike up to 3,400 km/60 kg; FP-2 front strike up to 700 km/200 kg).",
"Changes made: translated into English; five added rows (fibre-optic FPV, interceptors, middle-strike, support drones, jet-powered drone-missiles); examples replaced with systems current in 2026; layout and colour scheme redesigned; cost column omitted, exact unit prices rarely published. Category definitions for the original five rows follow Kryzhanivska/DataDriven; all other content is the author's synthesis."]
y+=24
for n in notes:
    for l in wrap(d,n,F(23),W-60):
        d.text((30,y),l,font=F(23),fill=(40,40,40)); y+=30
    y+=6
os.makedirs('/home/hatch/workspace/your_files/drone-table',exist_ok=True)
img.save('/home/hatch/workspace/your_files/drone-table/ukraine-drone-types-table-2026-english.png')
print(W,H)