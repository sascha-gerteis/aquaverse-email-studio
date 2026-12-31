"""Build the annual 2027 template release on the verified V7 package. No email sends."""
from pathlib import Path
from copy import deepcopy
from datetime import date,datetime
import json,sys,os,hashlib
ROOT=Path(__file__).resolve().parent
APP=ROOT/'app'/'Aquaverse-Email-Studio-V7'
p=APP/'creative.json'
D=json.loads(p.read_text(encoding='utf-8'))
rows=json.loads((ROOT/'annual-campaigns-2027.json').read_text(encoding='utf-8'))
assert len(rows)==52 and all(len(r)==10 for r in rows)
old=deepcopy(D['topics'])
bykey={t['key']:t for t in old}
manifest=json.loads((APP/'image-manifest.json').read_text(encoding='utf-8'))
photo={k:u for u,k in manifest['sources'].items()}
for k,v in manifest['photos'].items():
    assert hashlib.sha256((APP/'public-media'/v['file']).read_bytes()).hexdigest()==v['sha256'],k
months=['January','February','March','April','May','June','July','August','September','October','November','December']

# Each topic retains its original attraction-specific sections and receives a
# longer editorial treatment tailored to its audience and purpose.
profiles={
'family':[
('A day that works for different ages','Start with the experiences that appeal to the whole family, and let older children and adults choose their own highlights where appropriate. Agree on a meeting place and allow time for drinks, lunch and rest. Check current height, age and supervision requirements before choosing each attraction. It is the shared moments, not the number of rides, that make a family day memorable.','สนุกได้ตามวัยของทุกคน','เริ่มจากประสบการณ์ที่ทั้งครอบครัวสนใจ แล้วให้เด็กโตและผู้ใหญ่เลือกไฮไลต์ของตัวเองตามความเหมาะสม กำหนดจุดนัดพบ เผื่อเวลาดื่มน้ำ รับประทานอาหาร และพักผ่อน ตรวจสอบข้อกำหนดด้านส่วนสูง อายุ และผู้ดูแลก่อนเลือกเครื่องเล่น ความทรงจำร่วมกันสำคัญกว่าจำนวนเครื่องเล่นที่ได้ลอง'),
('Make your family checklist','Choose a date together, confirm current ticket eligibility for each guest and review official park guidance. Prepare swimwear, sun protection, a change of clothes and essentials your children need. Arrange transport and check the weather before you leave.','เช็กลิสต์ก่อนพาครอบครัวมาเที่ยว','เลือกวันที่สะดวกพร้อมกัน ตรวจสอบคุณสมบัติผู้ใช้บัตรแต่ละคนและคำแนะนำทางการ เตรียมชุดว่ายน้ำ อุปกรณ์กันแดด เสื้อผ้าเปลี่ยน และของจำเป็นของเด็ก จัดการเดินทางและตรวจสอบสภาพอากาศก่อนออกจากบ้าน')],
'thrill':[
('Build your own movie mission','Pick your favourite movie world as a starting point, then explore other areas of the park as the day unfolds. If some friends want a bigger thrill and others would rather take it easy, arrange a meeting point between attractions. Check current ride guidance and follow staff instructions; the best adventure is one everyone enjoys comfortably.','สร้างภารกิจภาพยนตร์ในแบบของคุณ','เริ่มจากโลกภาพยนตร์โปรด แล้วสำรวจโซนอื่นตามจังหวะของวัน หากเพื่อนบางคนอยากท้าทายและบางคนอยากพัก ให้กำหนดจุดนัดพบระหว่างกิจกรรม ตรวจสอบคำแนะนำเครื่องเล่นและปฏิบัติตามเจ้าหน้าที่ เพื่อให้ทุกคนสนุกอย่างสบายใจ'),
('Before the first splash','Share the date and ticket information with your crew, prepare suitable swimwear and a change of clothes, and allow for water breaks. Review attraction-specific requirements, weather updates and any current operating changes before travelling. Make room for photographs as well as rides.','ก่อนเริ่มสนุกกับการเล่นน้ำ','แชร์วันเที่ยวและข้อมูลบัตรกับเพื่อน เตรียมชุดว่ายน้ำที่เหมาะสมและเสื้อผ้าเปลี่ยน เผื่อเวลาดื่มน้ำ ตรวจสอบข้อกำหนดเฉพาะของเครื่องเล่น สภาพอากาศ และข้อมูลการเปิดให้บริการล่าสุดก่อนเดินทาง พร้อมเวลาเก็บภาพความประทับใจ')],
'friends':[
('Make the plan together','Choose the date in the group chat, agree on travel arrangements and let everyone vote on a few must-do experiences. If the group has different comfort levels, split into smaller groups when appropriate and reunite at an agreed meeting point. Leave room in the day for catching up, photographs and spontaneous discoveries.','วางแผนร่วมกันทั้งแก๊ง','เลือกวันในแชตกลุ่ม ตกลงการเดินทาง และให้ทุกคนโหวตกิจกรรมที่ไม่อยากพลาด หากความชอบต่างกัน สามารถแยกกลุ่มย่อยตามความเหมาะสมและกลับมาพบกันที่จุดนัดหมาย เผื่อเวลาพูดคุย ถ่ายรูป และค้นพบประสบการณ์ใหม่'),
('The practical part, done early','Use the official website to check ticket choices, current opening information and attraction restrictions for the day you choose. Arrange your transport and agree on what everyone needs to bring. That leaves more time for the part you came for: enjoying a day with your favourite people.','จัดการเรื่องพื้นฐานล่วงหน้า','ใช้เว็บไซต์ทางการตรวจสอบตัวเลือกบัตร เวลาเปิด และข้อกำหนดเครื่องเล่นสำหรับวันที่เลือก จัดการการเดินทางและตกลงสิ่งที่ต้องเตรียม จะได้เหลือเวลาสำหรับการสนุกกับคนโปรดของคุณ')],
'visit':[
('From arrival to the last photo','Before the trip, choose your ticket option and review current visitor information. On arrival, agree on a meeting place, explore the movie-inspired areas that interest your group and pause for refreshments when needed. Keep your plan flexible enough to accommodate different ride requirements and changing weather.','ตั้งแต่มาถึงจนถึงภาพสุดท้าย','ก่อนเดินทาง เลือกตัวเลือกบัตรและตรวจสอบข้อมูลผู้เข้าชม เมื่อมาถึง กำหนดจุดนัดพบ สำรวจโซนภาพยนตร์ที่กลุ่มสนใจ และพักเติมพลังเมื่อจำเป็น จัดตารางให้ยืดหยุ่นสำหรับข้อกำหนดเครื่องเล่นและสภาพอากาศที่เปลี่ยนแปลง'),
('A little preparation goes a long way','Bring suitable swimwear, sun protection and clothes to change into, and check the park guidance for permitted items. Plan your journey, confirm ticket eligibility and make sure everyone knows the meeting arrangements. Check current opening and attraction information before setting off.','เตรียมตัวนิดเดียว เที่ยวได้สบายขึ้น','เตรียมชุดว่ายน้ำ อุปกรณ์กันแดด และเสื้อผ้าเปลี่ยน ตรวจสอบคำแนะนำเกี่ยวกับสิ่งของที่อนุญาต วางแผนการเดินทาง ยืนยันคุณสมบัติผู้ใช้บัตร และให้ทุกคนทราบจุดนัดพบ ตรวจสอบเวลาเปิดและข้อมูลเครื่องเล่นก่อนออกเดินทาง')],
'offer':[
('What your next adventure could look like','Choose the movie-inspired experiences that appeal to your group and make a day of it. Whether you are taking the family, meeting friends or planning a return visit, leave time to explore and recharge between activities. Use the confirmed ticket details to decide whether the offer fits the people and date you have in mind.','วันผจญภัยครั้งต่อไปจะเป็นแบบไหน','เลือกประสบการณ์ธีมภาพยนตร์ที่กลุ่มชอบและเผื่อเวลาเที่ยวเต็มวัน ไม่ว่าจะพาครอบครัว พบเพื่อน หรือกลับมาเที่ยวอีกครั้ง ควรมีเวลาสำรวจและพักระหว่างกิจกรรม ใช้รายละเอียดบัตรที่ได้รับการยืนยันเพื่อตัดสินใจว่าตรงกับผู้เดินทางและวันที่ต้องการหรือไม่'),
('Check the details before purchasing','Read the complete eligibility, booking period, ticket validity, redemption method and inclusions. Compare the final total on the approved official booking channel, and keep your purchase confirmation. Confirm current opening information and attraction requirements for your intended visit.','ตรวจสอบรายละเอียดก่อนซื้อ','อ่านคุณสมบัติผู้มีสิทธิ์ ช่วงจอง อายุบัตร วิธีใช้สิทธิ์ และสิ่งที่รวมทั้งหมด เปรียบเทียบยอดสุดท้ายจากช่องทางจองทางการที่ได้รับการยืนยัน และเก็บหลักฐานการซื้อ ตรวจสอบเวลาเปิดและข้อกำหนดเครื่องเล่นสำหรับวันเที่ยว')],
'group':[
('Turn the idea into an itinerary','Start with the purpose of the trip and the client profile. Allow a realistic amount of time on site, coordinate arrival and departure around the wider travel programme, and agree on meeting points with the tour leader. Check attraction requirements, guest ages and accessibility questions before confirming a proposal.','เปลี่ยนไอเดียให้เป็นโปรแกรมเที่ยว','เริ่มจากวัตถุประสงค์และลักษณะลูกค้า กำหนดเวลาในสวนน้ำให้เหมาะสม ประสานเวลามาถึงและเดินทางกลับกับโปรแกรมโดยรวม ตกลงจุดนัดพบกับหัวหน้าทัวร์ ตรวจสอบข้อกำหนดเครื่องเล่น อายุ และคำถามด้านการเข้าถึงก่อนยืนยันข้อเสนอ'),
('What to send our team','Please include the proposed date or date range, expected attendance, age profile, preferred arrival and departure times, contact person and any specific requests. This gives our team a useful starting brief. Request current group conditions and written confirmation before communicating inclusions, rates or availability to clients.','ข้อมูลที่ควรส่งให้ทีมของเรา','ระบุวันที่หรือช่วงวันที่ จำนวนผู้เดินทางโดยประมาณ ช่วงอายุ เวลามาถึงและเดินทางกลับ ผู้ประสานงาน และความต้องการพิเศษ เพื่อให้ทีมมีบรีฟสำหรับหารือ ขอเงื่อนไขกรุ๊ปปัจจุบันและการยืนยันเป็นลายลักษณ์อักษรก่อนแจ้งสิ่งที่รวม ราคา หรือความพร้อมให้ลูกค้าทราบ')],
'corporate':[
('Shape the programme around your objective','A group outing can have different goals: celebrating an achievement, connecting colleagues, bringing employees and families together or adding a memorable activity to an incentive itinerary. Tell us the purpose of the event, expected attendance, desired format and participant needs. This helps the team discuss a programme that fits your brief.','ออกแบบโปรแกรมตามเป้าหมายองค์กร','กิจกรรมกรุ๊ปมีเป้าหมายที่แตกต่างกัน ทั้งฉลองความสำเร็จ สร้างความสัมพันธ์ รวมพนักงานและครอบครัว หรือเพิ่มประสบการณ์ในโปรแกรม Incentive แจ้งวัตถุประสงค์ จำนวนผู้ร่วมงาน รูปแบบที่ต้องการ และความต้องการของผู้เข้าร่วม เพื่อหารือโปรแกรมที่เหมาะกับบรีฟ'),
('Prepare a useful event brief','Share your preferred date range, estimated attendance, event timing, transport arrangements, and requests involving food, venues, accessibility or activities. If you have a budget range or procurement requirements, include those too. We can discuss current possibilities and clarify which arrangements need confirmation before you present them to the decision-maker.','เตรียมบรีฟงานให้ครบถ้วน','แจ้งช่วงวันที่ จำนวนคน เวลาจัดงาน การเดินทาง และความต้องการด้านอาหาร สถานที่ การเข้าถึง หรือกิจกรรม หากมีช่วงงบประมาณหรือข้อกำหนดจัดซื้อให้แจ้งด้วย เพื่อหารือทางเลือกปัจจุบันและสิ่งที่ต้องยืนยันก่อนนำเสนอต่อผู้ตัดสินใจ')],
'youth':[
('Plan for supervision and a comfortable pace','Organised youth and family groups benefit from clear expectations before arrival. Discuss the age range, supervising adults, attraction requirements and access considerations. Plan gathering points and suitable breaks, and ensure the transport timetable leaves enough time for the intended experiences. Confirm practical arrangements rather than promising unverified activities.','วางแผนการดูแลและจังหวะเที่ยว','กรุ๊ปเยาวชนและครอบครัวควรมีข้อมูลชัดเจนก่อนมาถึง หารือช่วงอายุ ผู้ดูแล ข้อกำหนดเครื่องเล่น และการเข้าถึง วางจุดรวมตัวและช่วงพักที่เหมาะสม และจัดตารางรถให้มีเวลาเพียงพอ ยืนยันการจัดการโดยไม่รับปากกิจกรรมที่ยังไม่ได้ตรวจสอบ'),
('Information for the organiser','Send the proposed date, child age range, estimated number of guests and accompanying adults, transport plan, organiser contacts and special requirements. Discuss current arrangements and share only confirmed instructions with teachers, parents or trip leaders before the visit.','ข้อมูลสำหรับผู้จัดกรุ๊ป','แจ้งวันที่ ช่วงอายุเด็ก จำนวนผู้เข้าชมและผู้ดูแล แผนรถรับส่ง ผู้ติดต่อ และความต้องการพิเศษ หารือการจัดการปัจจุบัน และส่งคำแนะนำที่ยืนยันแล้วให้ครู ผู้ปกครอง หรือหัวหน้าทริปก่อนมาเที่ยว')],
'fit':[
('Make the suggestion easy for clients to act on','Begin with the guest’s stay dates, travel preferences and people joining the trip. Share current official visitor information, including attraction requirements and ticket eligibility. Help guests set aside enough time for the experience rather than fitting it into a rushed itinerary. Confirm transport or additional arrangements separately.','ทำให้ลูกค้าตัดสินใจได้ง่าย','เริ่มจากวันที่พัก ความชอบด้านการเดินทาง และผู้ร่วมทริป แชร์ข้อมูลผู้เข้าชมทางการล่าสุด รวมถึงข้อกำหนดเครื่องเล่นและคุณสมบัติผู้ใช้บัตร ช่วยให้ลูกค้าเผื่อเวลาเที่ยวเพียงพอ ไม่จัดตารางแน่นเกินไป ยืนยันรถรับส่งหรือการจัดการเพิ่มเติมแยกต่างหาก'),
('Keep a clear enquiry path','For an independent visit, share official booking information and encourage the guest to check current conditions. For a larger party, send the preferred date, guest count, interests and special requests to our team. This keeps customer advice accurate and helps handle complex enquiries.','กำหนดช่องทางสอบถามให้ชัดเจน','สำหรับการเที่ยวอิสระ แชร์ข้อมูลจองทางการและแนะนำให้ลูกค้าตรวจสอบเงื่อนไขปัจจุบัน หากเป็นกลุ่มใหญ่ ส่งวันที่ จำนวนคน ความสนใจ และความต้องการพิเศษให้ทีม เพื่อให้คำแนะนำถูกต้องและจัดการคำขอที่ซับซ้อนได้ดีขึ้น')]
}
def profile(t):
    k=t.get('baseKey',t['key'])
    if t.get('template')=='Promotion':return 'offer'
    if t['audience']=='Agents':
        if k in ('agent-corporate','agent-team','agent-mice','agent-incentive','agent-celebration'):return 'corporate'
        if k in ('agent-school','agent-family','agent-family-holiday'):return 'youth'
        if k in ('agent-hotel','agent-fit'):return 'fit'
        return 'group'
    if k in ('family','parent-day','school-holiday','birthday'):return 'family'
    if k in ('ghostbusters','jumanji','thrill-guide','zombieland','halloween','movie-week'):return 'thrill'
    if k in ('friends','weekend','valentine','return'):return 'friends'
    return 'visit'
def section(title,text):return {'type':'text','title':title,'text':text}
def pic(key,th):
    caption={'ghostbusters':'โซน Ghostbusters','family':'ประสบการณ์สำหรับครอบครัว','jumanji':'โลกผจญภัย Jumanji','wavepool':'สระคลื่น Aquaverse','park':'บรรยากาศใน Aquaverse','park-action':'วันสนุกในสวนน้ำ','corporate':'บรรยากาศกิจกรรมกรุ๊ป','team':'กิจกรรมร่วมกันที่ Aquaverse','venue':'พื้นที่จัดกิจกรรม','group':'ประสบการณ์เที่ยวเป็นกลุ่ม','slides':'บรรยากาศสวนน้ำและเครื่องเล่น'}[key] if th else manifest['photos'][key]['name']
    return {'type':'image','url':photo[key],'title':caption,'alt':caption}
def expand(t):
    pr=profile(t)
    for th in (False,True):
        v=t['TH'] if th else t
        prev=json.loads(v.get('blocks','[]'))
        sections=[x for x in prev if x.get('type')=='text']
        assert len(sections)>=2,t['key']
        context=[section(x[2 if th else 0],x[3 if th else 1]) for x in profiles[pr]]
        keys=[]
        hero=manifest['sources'].get(t['image'])
        for b in prev:
            k=manifest['sources'].get(b.get('url'))
            if b.get('type')=='image' and k and k!=hero and k not in keys:keys.append(k)
        pool=['corporate','venue','group','team','park-action'] if t['audience']=='Agents' else ['park-action','park','family','wavepool','slides','jumanji','ghostbusters']
        for k in pool:
            if k!=hero and k not in keys:keys.append(k)
        cta={'type':'button','title':('สอบถามโปรแกรมกรุ๊ป' if t['audience']=='Agents' else 'สำรวจสวนน้ำและตัวเลือกบัตร') if th else ('Discuss your group programme' if t['audience']=='Agents' else 'Explore the park & ticket options'),'url':t['url']}
        end={'type':'button','title':('ติดต่อทีม Aquaverse' if t['audience']=='Agents' else 'วางแผนวันเที่ยวของคุณ') if th else ('Contact the Aquaverse team' if t['audience']=='Agents' else 'Plan your next visit'),'url':t['url']}
        if t['audience']=='Agents':
            conclusion=section('มาร่วมวางแผนกับเรา' if th else 'Let us help with the next step','ส่งรายละเอียดที่มีอยู่ให้ทีมได้แม้โปรแกรมยังไม่สรุป เราสามารถหารือทางเลือกให้ตรงกับลูกค้า และช่วยให้คุณรวบรวมข้อมูลที่ต้องยืนยันก่อนจัดทำข้อเสนอ' if th else 'You do not need a finished itinerary to start the conversation. Send the details you already have and we can discuss options that suit your client, identify what needs to be confirmed and move from an initial enquiry towards a clear proposal.')
        else:
            conclusion=section('พร้อมออกไปสนุกแล้วหรือยัง?' if th else 'Your next adventure starts here','ชวนคนที่อยากไปด้วยกัน เลือกวันที่สะดวก และสำรวจข้อมูลล่าสุดผ่านช่องทางทางการ ไม่ว่าจะมาเที่ยวครั้งแรกหรือกลับมาอีกครั้ง ขอให้ทุกคนได้เลือกกิจกรรมที่ชอบและสร้างความทรงจำดี ๆ ด้วยกัน' if th else 'Share this idea with the people you want to take along. Choose a date, explore the current official information and decide what you want your day to look like. Whether it is your first visit or a return trip, make the experience your own.')
        v['blocks']=json.dumps([sections[0],pic(keys[0],th),context[0],cta,pic(keys[1],th),sections[1],context[1],pic(keys[2],th),conclusion,end],ensure_ascii=False,separators=(',',':'))
    if t.get('template')=='Promotion':t['layout']='offer'
    elif t['audience']=='Agents':t['layout']='rich-partner'
    else:t['layout']='rich-poster' if t.get('layout') in ('cinema','offer','feature') else 'rich-magazine'
    return t

# Two distinct consumer design families plus a partner-specific layout.
# Retain the exact footer anchor required by the existing JS editor.
base=D['layouts']['offer']
prefix,_=base.split('<tr><td class="pad" style="padding:21px 32px;background:[[dark]];',1)
footer_marker='<tr><td class="pad" style="padding:23px 32px;background:#f2f5f8'
footer=footer_marker+base.split(footer_marker,1)[1]
prefix=prefix.replace('max-width:620px;background:#ffffff','max-width:620px;background:#ffffff;border:1px solid #dce3ec')
brand_dark='<tr><td class="pad" style="padding:22px 32px;background:[[dark]];color:#ffffff;border-bottom:5px solid [[accent]]"><table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr><td>[[brand]]</td><td align="right" style="font-size:10px;letter-spacing:1.2px;font-weight:bold;color:#ffffff">[[edition]]</td></tr></table></td></tr>'
brand_white='<tr><td class="pad" style="padding:20px 32px;background:#ffffff;color:[[dark]];border-bottom:5px solid [[accent]]"><table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr><td>[[brand]]</td><td align="right" style="font-size:10px;letter-spacing:1px;color:[[action]];font-weight:bold">[[edition]]</td></tr></table></td></tr>'
def hero(dark=True,offer=False):
    bg='[[dark]]' if dark else '#ffffff';fg='#ffffff' if dark else '[[dark]]';soft='#e1e9f3' if dark else '#36516b';ink='[[accent]]' if dark else '[[action]]'
    return '<tr><td class="pad" style="padding:34px 32px 36px;background:'+bg+';color:'+fg+'"><div style="font-size:11px;letter-spacing:1.6px;font-weight:bold;color:'+ink+';text-transform:uppercase;margin-bottom:13px">[[eyebrow]]</div><h1 class="headline" style="font-size:45px;line-height:1.08;letter-spacing:-1.2px;font-weight:800;margin:0;color:'+fg+'">[[headline]]</h1>'+('[[priceblock]]' if offer else '')+'<p style="font-size:18px;line-height:1.6;margin:18px 0 0;color:'+soft+'">[[preheader]]</p>[[herocta]]</td></tr>'
ribbon='<tr><td class="pad" style="background:[[accent]];color:[[dark]];padding:14px 32px;font-weight:bold;font-size:12px;letter-spacing:1.3px;text-align:center">[[sectionlabel]]</td></tr>'
body='<tr><td class="pad" style="padding:32px 32px 18px;background:#ffffff">[[body]]</td></tr>'
closing='<tr><td class="pad" style="padding:12px 32px 30px;background:#ffffff">[[secondarycta]][[terms]]</td></tr>'
D['layouts']['rich-poster']=prefix+brand_dark+hero()+'[[photo]]'+ribbon+body+'[[extras]]'+closing+footer
D['layouts']['rich-magazine']=prefix+brand_white+'[[photo]]'+hero(False)+ribbon+body+'[[extras]]'+closing+footer
D['layouts']['rich-partner']=prefix+brand_dark+'[[photo]]'+hero(False)+body+'[[featureblock]]'+ribbon+'[[extras]]'+closing+footer
D['layouts']['offer']=prefix+brand_dark+hero(True,True)+'[[photo]]'+ribbon+body+'[[extras]]'+closing+footer
for key in list(D['layouts']):
    if key in ('offer','rich-poster','rich-magazine','rich-partner'):continue
    D['layouts'][key]=D['layouts']['rich-partner' if key in ('brief','checklist') else 'rich-poster' if key in ('cinema','feature') else 'rich-magazine']
D['html']=D['layouts']['rich-magazine']
annual=[]
for w,r in enumerate(rows,1):
    tuesday=date.fromisocalendar(2027,w,2)
    for off,audience in [(0,'B2C'),(5,'Agents')]:
        key,subject,subject_th,intro,intro_th=r[off:off+5]
        t=deepcopy(bykey[key]);assert t['audience']==audience
        t.update(key='2027-W%02d-%s'%(w,audience),baseKey=key,month=tuesday.month,week=w,manualOnly=True)
        t['label']=months[tuesday.month-1]+' · '+subject
        t['name']=subject;t['headline']=subject;t['preheader']=intro.split('. ')[0].rstrip('.')+'.'
        t['body']=intro+'\n\n'+t['body']
        v=t['TH'];v['name']=subject_th;v['headline']=subject_th;v['preheader']=intro_th;v['body']=intro_th+'\n\n'+v['body']
        if audience=='B2C':t['layout']='cinema' if w%2 else 'editorial'
        annual.append(expand(t))
offers=[]
for i in range(1,13):
    t=deepcopy(bykey['offer']);label=f'{i}.{i}'
    t.update(key=f'2027-offer-{i:02}',baseKey='offer',month=i,manualOnly=True,
        label=months[i-1]+' · '+label+' offer design (confirm details)',
        name=label+' | Your next Aquaverse adventure',headline=label+' ticket campaign',
        preheader='Discover the current ticket details and plan your next day out.',
        body='Check the current ticket offer through the official booking channel. Add the confirmed price, eligibility, dates and booking link before publishing this promotion.\n\nPlan a movie-inspired day with friends or family. Check that the offer fits your preferred visit date, and read the full conditions before purchasing.',
        price='',originalPrice='',terms='')
    t['TH'].update(name=label+' | วันสนุกครั้งต่อไปที่ Aquaverse',headline='แคมเปญบัตร '+label,
        preheader='ดูรายละเอียดบัตรปัจจุบันและวางแผนเที่ยวครั้งต่อไป',
        body='ตรวจสอบข้อเสนอผ่านช่องทางจองทางการ กรุณาเพิ่มราคา เงื่อนไข ระยะเวลา และลิงก์จองที่ยืนยันแล้วก่อนส่งโปรโมชั่น\n\nวางแผนวันเที่ยวธีมภาพยนตร์กับเพื่อนหรือครอบครัว ตรวจสอบว่าข้อเสนอตรงกับวันเที่ยวที่ต้องการและอ่านเงื่อนไขทั้งหมดก่อนซื้อ')
    offers.append(expand(t))
D['topics']=[*annual,*offers,*[expand(t) for t in old]]
p.write_text(json.dumps(D,ensure_ascii=False,separators=(',',':')),encoding='utf-8')
def change(path,fn):
    path=APP/path;src=path.read_text(encoding='utf-8');result=fn(src)
    assert result!=src,path
    path.write_text(result,encoding='utf-8')
def replace(src,a,b):
    assert a in src, a[:100]
    return src.replace(a,b)
change('creative.py',lambda s:replace(s,'VERSION=8','VERSION=9'))
def patch_planner(s):
    s=replace(s,"'weeks':13","'weeks':52")
    s=replace(s,'import hashlib, json, pathlib','import hashlib, json, pathlib, os')
    s=replace(s,"'media':[]","'media':default_media()")
    s=replace(s,'def default_state():',"""def default_media():
 host=os.environ.get('RENDER_EXTERNAL_HOSTNAME','')
 if not host:return []
 manifest=json.loads((pathlib.Path(__file__).parent/'image-manifest.json').read_text(encoding='utf-8'))
 return [{'name':manifest['photos'][k]['name'],'original':u,'url':'https://'+host+'/media/'+manifest['photos'][k]['file'],'bundledImage':k,'verified':True} for u,k in manifest['sources'].items()]
def default_state():""")
    s=replace(s,"copy=creative(audience,num-1,cfg.get(prefix+'Language','EN'),season)","copy=creative(audience,num-1,cfg.get(prefix+'Language','EN'),f'2027-W{num:02d}-{audience}' if year==2027 else season)")
    return s
change('planner.py',patch_planner)
change('server.py',lambda s:replace(s,'min(13,int(data[k]))','min(52,int(data[k]))'))
def patch_index(s):
    a=s.index('const CREATIVE=')+len('const CREATIVE=')
    _,n=json.JSONDecoder().raw_decode(s[a:])
    s=s[:a]+json.dumps(D,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')+s[a+n:]
    s=replace(s,'weeks:13','weeks:52')
    s=replace(s,'[1,2,3,4,6,8,13]','[1,2,3,4,6,8,13,26,39,52]')
    s=replace(s,'creativeVersion:8','creativeVersion:9')
    s=replace(s,'c.creativeVersion=8','c.creativeVersion=9')
    s=replace(s,"String(c.creativeVersion)==='8'","String(c.creativeVersion)==='9'")
    s=replace(s,"const layoutLabels={","const layoutLabels={'rich-poster':'Cinematic poster','rich-magazine':'Photo magazine','rich-partner':'Partner proposal',")
    s=replace(s,"function templates(){","let annualMonth='1';\nconst monthNames=['January','February','March','April','May','June','July','August','September','October','November','December'];\nfunction annualFilter(t){return galleryQuery.trim()||annualMonth==='all'||(annualMonth==='reusable'?!t.month:String(t.month)===annualMonth)}\nfunction monthSelector(){return '<select aria-label=\"Campaign month\" style=\"max-width:160px\" onchange=\"annualMonth=this.value;render()\">'+[['all','All designs'],['reusable','Evergreen'],...monthNames.map((m,i)=>[String(i+1),m+' 2027'])].map(([v,l])=>'<option value=\"'+v+'\" '+(annualMonth===v?'selected':'')+'>'+l+'</option>').join('')+'</select>'}\nfunction templates(){")
    s=replace(s,"CREATIVE.topics.filter(t=>(libraryScope","CREATIVE.topics.filter(t=>annualFilter(t)&&(libraryScope")
    s=replace(s,'<div class="right"><select aria-label="Template language"','<div class="right">DOLLAR{monthSelector()}<select aria-label="Template language"'.replace('DOLLAR','$'))
    s=replace(s,'Reusable marketing emails for Aquaverse customers and travel partners.','Full 2027 campaign collection: weekly visitor and partner emails, seasonal offer designs and reusable concepts.')
    s=replace(s,'function genDemo(){','function annualKeyFor(d,a){const dt=new Date(d+"T12:00:00Z");const thu=new Date(dt);thu.setUTCDate(thu.getUTCDate()+3-((thu.getUTCDay()+6)%7));const y=thu.getUTCFullYear();const jan=new Date(Date.UTC(y,0,4));jan.setUTCDate(jan.getUTCDate()+3-((jan.getUTCDay()+6)%7));const w=1+Math.round((thu-jan)/604800000);return y===2027?"2027-W"+String(w).padStart(2,"0")+"-"+a:""}\nfunction genDemo(){')
    s=replace(s,"cfg[p+'Language']||'EN');S.campaigns.push","cfg[p+'Language']||'EN',annualKeyFor(d,a));S.campaigns.push")
    s=replace(s,"height:590px;background:#eaf0f6","height:700px;background:#eaf0f6")
    s=replace(s,"This design uses a bundled reference photograph until the public image library is linked. Open Image setup before sending.","Full email preview · scroll to see all sections. Verify images and offer details before sending.")
    s=s.replace('Start the included local server to sync real data.','Open the live workspace to sync real data.').replace('Open the workspace from START-WINDOWS.bat, not a hosted preview.','Open the private live workspace link.')
    return s
change('index.html',patch_index)
# Only the 11 original marketing images are public. Workspace data, settings
# and Brevo credentials remain behind the existing private access mechanism.
start=ROOT/'start.py';s=start.read_text(encoding='utf-8')
s=replace(s,"        if path == '/healthz':", """        if path.startswith('/media/'):
            allowed={'ghostbusters.jpg','family.jpg','jumanji.jpg','wavepool.jpg','park.jpg','park-action.jpg','corporate.jpg','team.jpg','venue.jpg','group.jpg','slides.jpg'}
            name=path[len('/media/'):]
            if name not in allowed:return self.out({'error':'Not found'},404)
            raw=(root/'public-media'/name).read_bytes()
            self.send_response(200)
            self.send_header('Content-Type','image/jpeg')
            self.send_header('Content-Length',str(len(raw)))
            self.send_header('Cache-Control','public, max-age=86400')
            self.send_header('X-Content-Type-Options','nosniff')
            self.end_headers()
            self.wfile.write(raw)
            return
        if path == '/healthz':""")
start.write_text(s,encoding='utf-8')
# Exercise the real renderer/planner without a Brevo key or live sends.
sys.path.insert(0,str(APP))
from creative import creative,render,DATA
import planner,production
from html.parser import HTMLParser
class Scan(HTMLParser):
    def __init__(self,h):
        super().__init__();self.images=[];self.h2=0;self.links=[];self.feed(h)
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='img':self.images.append(a.get('src'))
        if tag=='h2':self.h2+=1
        if tag=='a':self.links.append(a.get('href'))
for t in DATA['topics']:
    for lang in ('EN','TH'):
        c=creative(t['audience'],0,lang,t['key'])
        h=render(c);scan=Scan(h)
        assert scan.h2>=5 and len(set(scan.images))>=4,(t['key'],lang,scan.h2,scan.images)
        assert len(json.loads(c['blocks']))==10 and len(scan.links)>=4,t['key']
        assert '[[extras]]' not in h and '{{ unsubscribe }}' in h and 'data:image' not in h
        assert len(h.encode('utf-8'))<100000,t['key']
        assert all(u in manifest['sources'] for u in scan.images),t['key']
        production.validate_campaign(c)
s=planner.default_state()
dt=datetime(2026,12,31,18,0,tzinfo=planner.TZ)
campaigns=planner.generate(s,dt)
annual_campaigns=[x for x in campaigns if x['date'].startswith('2027-')]
assert len(annual_campaigns)==104,len(annual_campaigns)
assert len({x['creativeKey'] for x in annual_campaigns})==104
assert all(x['status']=='Review' and not x.get('remoteId') for x in annual_campaigns)
assert not planner.generate(s,dt)
assert len(DATA['topics'])==160
print('ANNUAL_2027_VERIFIED: 104 calendar drafts, 12 manual offer templates, 44 upgraded evergreen designs, 320 bilingual renders. No Brevo writes.',flush=True)
