from PIL import Image, ImageDraw, ImageFont
import os
BAND=100
cols=[("Category",340),("Description",430),("Application",430),("Capabilities / technical development",500),("Examples**",500)]
W=BAND+sum(c for _,c in cols)+20
groups=[
("COMBAT",(38,50,56),[
('Reconnaissance multicopters', 'Small multicopters such as the DJI Mavic and Ukrainian equivalents', 'Tactical surveillance; artillery correction; support to FPV drones', 'Frequency agility under EW; Ukrainian alternatives to DJI systems', 'DJI****; Ukrainian Mavic-class substitutes (nine codified makers)'),
('Reconnaissance fixed-wing', 'Fixed-wing surveillance systems, longer endurance than multicopters', 'Frontline and operational reconnaissance; target acquisition', 'Improved reconnaissance through frequency switching and onboard data processing', 'Skyeton (Raybird); Athlon Avia (Furia); DeViRo (Leleka-100); Ukrspecsystems (Shark, PD-2)'),
('Attack FPV drones***', 'One-way attack drones with FPV', 'Direct attacks on enemy personnel and equipment', 'Mass production at scale; improved video links and control under EW', 'TAF Industries (Kolibri); Vyriy Industries; General Chereshnya; SkyFall (Shrike)'),
('Fibre-optic FPV drones', 'One-way attack drones controlled via fibre-optic cable', 'Direct attacks; control link not susceptible to radio jamming', 'Longer spools, greater range; mass codification (231 models in 2026)', 'TAF Industries (Last Mile); General Chereshnya; 231 models codified in 2026'),
('Bomber drones', 'Reusable heavy multicopters dropping military payloads; typical example: the Vampire drone', 'Payloads dropped on enemy positions, mainly at night', 'Improved release mechanisms; night operations; self-defence against FPVs reported', 'SkyFall (Vampire); Wild Hornets (Queen Hornet); Reactive Drone (Kazhan)'),
('Middle-strike UAVs', 'Fixed-wing, electric or combustion; payload >5 kg; MoD band 30-200 km, larger types reach further', 'Strikes on targets behind the front line', 'Standardisation of light/heavy/classic sub-classes; 32 models codified', 'Fire Point FP-2 (front strike, up to 700 km, 200 kg claimed); DeViRo Bulava; Ukrspecsystems RAM-2X'),
('Long-range drones', 'Long-range one-way attack drones (FP-1, An-196 Liutyi, UJ-26 Beaver)', 'Attacks on targets deep in enemy territory', 'Extended range and payload capacity; complex routing around air defences', 'Fire Point FP-1 (deep strike, up to 3,400 km claimed); Antonov An-196 Liutyi; Ukrjet UJ-26 Beaver'),
('Jet-powered drone-missiles†', 'Jet-propelled one-way strike systems on the boundary between drone and cruise missile', 'Fast strikes on targets deep in enemy territory', 'Jet propulsion, higher speed; blurring of drone/missile categories', 'Peklo; Palianytsia; Bars; Ruta (Destinus, Netherlands)'),
]),
("COMBAT SUPPORT",(0,105,110),[
('Interceptor drones', 'Counter-UAS drones against Shahed-type and reconnaissance drones', 'Air defence: kinetic interception of incoming strike drones', 'High speed, rapid scaling; 42 models codified in 2026', 'SkyFall (P1-SUN); Wild Hornets (Sting); General Chereshnya (Bullet); Octopus (8,000 ordered)'),
('Enabling drones', 'Mother drones, communications relays, decoys and aerostats/balloons', 'Extending FPV range; communications relay; saturating enemy air defence', 'Mother drones carrying FPVs; repeater carriers; decoys as separate Brave1 Market categories', 'Brave1 Market categories: mother UAV, repeater carrier, aerostat, false targets'),
('Engineering drones', 'Drones with specialised sensors or payloads for engineer tasks', 'Mine detection and mapping; mine laying', 'Low-altitude autonomous flight with induction coils and sensors; real-time data processing', 'ST1 mine-detection drone (tested within Brave1 since 2023)'),
]),
("COMBAT SERVICE SUPPORT",(140,90,20),[
('Logistics drones', 'Heavy multicopters carrying cargo to forward positions', 'Supplying isolated positions with ammunition, food and medicine', 'Modular payloads of 30 kg and more; reconfiguration between strike and logistics roles', 'Gurzuf Defence (Heavy Shot)'),
('Evacuation drones', 'Heavy multicopters with a stretcher or medical module', 'Evacuating wounded from the kill zone where ground vehicles cannot reach', 'Payloads up to 150 kg; dual links (Starlink and radio); net self-defence reported; first aerial evacuations in October 2026', 'SkyFall (StarGate); Gurzuf Defence (Ayudag-6)'),
]),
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
tmp=Image.new('RGB',(W,100),'white'); d=ImageDraw.Draw(tmp)
pad=14; lh=30
group_heights=[]
for label,colour,rows in groups:
    hs=[]
    for r in rows:
        h=0
        for (name,cw),cell in zip(cols,r):
            h=max(h,len(wrap(d,cell,F(24,True) if name=='Category' else F(24),cw-2*pad))*lh)
        hs.append(h+2*pad)
    group_heights.append(hs)
notes=["*  Functional categories per the classification of the Ministry of Defence of Ukraine, expanded with categories that emerged in 2026 codification and Brave1 Market practice (fibre-optic FPV, interceptors, middle-strike, enabling, engineering, logistics and evacuation drones). Synthesis; no single Ukrainian document lists all thirteen rows. The grouping into combat, combat support and combat service support follows NATO doctrine and is the author's analytical overlay, not a Ukrainian classification. The same airframe can appear in more than one row when its function changes with the module fitted, for example Heavy Shot as bomber and logistics drone.",
"**  Illustrative.  ***  First Person View.  ****  Chinese manufacturer DJI long held a near-monopoly in this segment with its Mavic drone; Ukrainian Mavic-class alternatives are now codified and in production.",
"† Caveat: jet-powered drone-missiles sit on the boundary between UAV and cruise missile: CSIS classifies Peklo, Palianytsia and Bars as cruise missiles; the Dutch Ministry of Defence describes Ruta as both drone and cruise missile; Brave1 Market does not list them in its UAV catalogue; included here for completeness. FP-5 Flamingo omitted: consistently classified as a cruise missile.",
"Reference: Adapted and updated by the author from Kryzhanivska, Olena (2025), 'Drohnenkrieg in der Ukraine: Das Zusammenspiel von High- und Low-Tech', Ukraine-Analysen, no. 321, 17 November 2025, Table 1, p. 9, DOI: 10.31205/UA.321.01, https://www.bpb.de/system/files/dokument_pdf/ukraineanalysen321.pdf, itself based on DataDriven Research and Consultancy (2025), 'Game changer: yak vidkryttya eksportu vplyne na ukrayinskykh vyrobnykiv BPLA?' [How will the opening of exports affect Ukrainian UAV manufacturers?], 25 pp.",
"Update sources (accessed 29-30 December 2026): Ministry of Defence of Ukraine, UAV codification reporting 2026 (413 systems codified in H1 2026; 650 by September 2026, incl. 238 strike copters, 231 fibre-optic, 42 interceptors, 32 middle-strike, 9 deep-strike); Brave1 Market catalogue, https://market-brave1.delta.mil.gov.ua/katalog/ (2,801 UAV products; categories incl. mother UAV, repeater carrier, aerostat, false targets); Fire Point, FP-1/FP-2 data, https://firepoint.technology/en/uav-systems-fp-1-fp-2/ (FP-1 deep strike up to 3,400 km/60 kg; FP-2 front strike up to 700 km/200 kg); SkyFall StarGate evacuation drone and first aerial evacuations, reported October-November 2026; ST1 mine-detection drone, Brave1 testing reported November 2023.",
"Changes made: translated into English; eight added rows (fibre-optic FPV, interceptors, middle-strike, enabling, engineering, logistics and evacuation drones, jet-powered drone-missiles); rows grouped by doctrinal function; examples replaced with systems current in 2026; layout and colour scheme redesigned; cost column omitted, exact unit prices rarely published. Category definitions for the original five rows follow Kryzhanivska/DataDriven; all other content is the author's synthesis."]
note_h=sum(len(wrap(d,n,F(23),W-60))*30+6 for n in notes)+24
H=150+64+sum(sum(hs) for hs in group_heights)+note_h+30
img=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(img)
d.text((30,28),'Table 1:  Ukrainian aerial drone categories and their capabilities:',font=F(40,True),fill='black')
d.text((30,82),'Overview of the aerial drone types employed (Ukraine, updated December 2026)',font=F(40,True),fill='black')
y=150; x=10+BAND
d.rectangle([10,y,10+BAND,y+64],fill=(38,50,56),outline=(38,50,56),width=2)
for name,cw in cols:
    d.rectangle([x,y,x+cw,y+64],fill=(38,50,56),outline=(38,50,56),width=2)
    lines=wrap(d,name,F(25,True),cw-2*pad)
    for i,l in enumerate(lines): d.text((x+cw/2,y+8+i*lh),l,font=F(25,True),fill='white',anchor='ma')
    x+=cw
y+=64
ri=0
for (label,colour,rows),hs in zip(groups,group_heights):
    gh=sum(hs)
    d.rectangle([10,y,10+BAND,y+gh],fill=colour,outline=colour,width=2)
    # rotated label
    fs=24 if len(label)<=14 else 17
    tw=int(d.textlength(label,font=F(fs,True)))+20
    label_img=Image.new('RGBA',(tw,60),(0,0,0,0))
    ld=ImageDraw.Draw(label_img)
    ld.text((tw/2,30),label,font=F(fs,True),fill='white',anchor='mm')
    label_img=label_img.rotate(90,expand=True)
    img.paste(label_img,(10+BAND//2-label_img.width//2,y+gh//2-label_img.height//2),label_img)
    d=ImageDraw.Draw(img)
    for r,h in zip(rows,hs):
        x=10+BAND
        for (name,cw),cell in zip(cols,r):
            if ri%2==1: d.rectangle([x,y,x+cw,y+h],fill=(245,247,248))
            d.rectangle([x,y,x+cw,y+h],outline=(120,130,135),width=2)
            font=F(24,True) if name=='Category' else F(24)
            for i,l in enumerate(wrap(d,cell,font,cw-2*pad)):
                d.text((x+pad,y+pad+i*lh),l,font=font,fill='black')
            x+=cw
        y+=h; ri+=1
y+=24
for n in notes:
    for l in wrap(d,n,F(23),W-60):
        d.text((30,y),l,font=F(23),fill=(40,40,40)); y+=30
    y+=6
os.makedirs('/home/hatch/workspace/your_files/drone-table',exist_ok=True)
img.save('/home/hatch/workspace/your_files/drone-table/ukraine-drone-types-table-2026-english.png')
print(W,H)
