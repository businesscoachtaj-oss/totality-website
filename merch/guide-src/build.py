import math
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import mm

OR=colors.HexColor('#ED8008'); INK=colors.HexColor('#272626'); MUTE=colors.HexColor('#5d6168'); TINT=colors.HexColor('#FFF4E8'); GREEN=colors.HexColor('#1E7F4F')
# CHANGED (3 Dec 2026, Taj): the gym or PT keeps 75% of the profit, Totality 25%. A trainer at a gym who
# makes the sale shares the 75% with the gym, 37.5% each. Same maths as lib/merch.ts (in cents).
def split(price,cost,postage=0.0,trainer=False):
    pc,cc,po=round(price*100),round(cost*100),round(postage*100)
    card=round((pc+po)*0.0165)+30; profit=max(0,pc-cc-card)
    if not trainer:
        biz=math.floor(profit*0.75); return card/100,profit/100,(profit-biz)/100,biz/100,0
    each=math.floor(profit*0.375); return card/100,profit/100,(profit-2*each)/100,each/100,each/100
H1=ParagraphStyle('h1',fontName='Helvetica-Bold',fontSize=26,leading=30,textColor=INK,spaceAfter=6)
LEAD=ParagraphStyle('lead',fontName='Helvetica',fontSize=12.5,leading=18,textColor=MUTE,spaceAfter=14)
H2=ParagraphStyle('h2',fontName='Helvetica-Bold',fontSize=15,leading=19,textColor=INK,spaceBefore=12,spaceAfter=6)
B=ParagraphStyle('b',fontName='Helvetica',fontSize=11,leading=16,textColor=INK,spaceAfter=5)
SM=ParagraphStyle('sm',fontName='Helvetica',fontSize=9,leading=13,textColor=MUTE)
def bullets(items): return [Paragraph('&bull;&nbsp; '+i,B) for i in items]
def money(x): return f"A${x:,.2f}"
story=[]
story+= [Paragraph('How merch works on Totality',H1),
 Paragraph('Sell your own branded merch and gym gear from your app. Nothing to stock, nothing to post and nothing to pay upfront. You earn a share of the profit on every sale.',LEAD)]
steps=[['1','You pick the products','Choose from hundreds of products. Add your logo to clothing, hats, bags and bottles, or sell ready-made gear like bands and skipping ropes.'],
       ['2','You set the price','Totality suggests a price. You can charge anything above the lowest price, which covers the cost and the card fee.'],
       ['3','Members buy in the app','Products show in your shop with a Merch filter. Members pay by card, the same way they pay for anything else.'],
       ['4','It is made and sent to them','The supplier makes it (or picks it from the warehouse) and posts it straight to the member. Tracking shows in their app.'],
       ['5','You get paid your share','You keep 75% of the profit. Your share shows in the app and goes to your connected Stripe payouts account after each sale.']]
t=Table([[Paragraph(f'<font color="#ED8008"><b>{n}</b></font>',ParagraphStyle('n',fontName='Helvetica-Bold',fontSize=16,leading=18)),Paragraph(f'<b>{a}</b><br/>{b}',B)] for n,a,b in steps],colWidths=[12*mm,150*mm])
t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('BOTTOMPADDING',(0,0),(-1,-1),6),('BACKGROUND',(0,0),(-1,-1),TINT),('LEFTPADDING',(0,0),(-1,-1),8),('TOPPADDING',(0,0),(-1,-1),6)]))
story+=[t]
story+=[Paragraph('Who earns what',H2),
 Paragraph('<b>Profit</b> is what the member pays, minus the cost to make and send the product, minus the card fee (1.65% plus 30c).',B)]
rows=[['Who made the sale','Share of the profit'],['Gym owner, on the gym\'s shop','Gym 75%, Totality 25%'],['Solo PT (with the POS add-on)','PT 75%, Totality 25%'],['Trainer who works at a gym','Trainer 37.5%, gym 37.5%, Totality 25%']]
tt=Table(rows,colWidths=[85*mm,77*mm])
tt.setStyle(TableStyle([('FONT',(0,0),(-1,0),'Helvetica-Bold',10.5),('FONT',(0,1),(-1,-1),'Helvetica',10.5),('TEXTCOLOR',(0,0),(-1,-1),INK),('LINEBELOW',(0,0),(-1,-1),0.5,colors.HexColor('#E6E7EA')),('BOTTOMPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),7),('BACKGROUND',(0,0),(-1,0),TINT)]))
story+=[tt,Spacer(1,8)]
price,cost,post=39.0,17.99,10.91
c,p,tot,g,_=split(price,cost,post); c3,p3,tot3,g3,tr3=split(price,cost,post,True)
ex=[['A Bella + Canvas tee with your logo, sold for '+money(price),'',''],['Member pays for the tee',money(price),''],['Made and printed','- '+money(cost),''],['Card fee (on the tee and postage)','- '+money(c),''],['Profit',money(p),''],
    ['','Sold by the gym or a solo PT','Sold by a trainer at a gym'],['You (gym or PT)',money(g),money(g3)+' (gym)'],['Trainer','',money(tr3)],['Totality',money(tot),money(tot3)]]
te=Table(ex,colWidths=[62*mm,50*mm,50*mm])
te.setStyle(TableStyle([('FONT',(0,0),(-1,-1),'Helvetica',10.5),('FONT',(0,0),(-1,0),'Helvetica-Bold',11),('SPAN',(0,0),(-1,0)),('FONT',(0,4),(-1,4),'Helvetica-Bold',10.5),('FONT',(0,5),(-1,5),'Helvetica-Bold',9.5),('TEXTCOLOR',(0,5),(-1,5),MUTE),('LINEABOVE',(0,4),(-1,4),0.8,INK),('LINEABOVE',(0,5),(-1,5),0.5,colors.HexColor('#E6E7EA')),('ALIGN',(1,1),(-1,-1),'RIGHT'),('TEXTCOLOR',(1,6),(-1,7),GREEN),('FONT',(1,6),(-1,7),'Helvetica-Bold',10.5),('BOTTOMPADDING',(0,0),(-1,-1),5)]))
story+=[KeepTogether([Paragraph('Example',H2),te]),Paragraph(f'Postage ({money(post)} for this tee to Sydney) is added at checkout and paid by the member, so it does not come out of your share. Costs are today\'s supplier prices in A$.',SM)]
story+=[Paragraph('What you can sell',H2)]+bullets(['<b>With your logo:</b> tees, tanks, polos, hoodies, leggings, joggers, caps, beanies, bags, bottles, towels, socks, stickers and wall art. Brands include Adidas, Under Armour, Champion, AS Colour, Bella + Canvas, Comfort Colors and Gildan.',
 '<b>Ready-made gear:</b> resistance bands, skipping ropes, wrist wraps, gym bags and more. Every item is checked by Totality before it is listed.',
 '<b>Coming soon:</b> dumbbells, kettlebells, plates and benches from Australian warehouses.'])
story+=[Paragraph('Who can sell',H2)]+bullets(['<b>Gym owners</b> can sell merch with the gym\'s logo and any gear in the list.','<b>Solo PTs</b> can do the same with the POS add-on, using their own brand.','<b>Trainers at a gym</b> share their gym\'s merch with their clients and earn 37.5% of the profit on every sale they make. The gym gets 37.5% too.'])
story+=[Paragraph('Good to know',H2)]+bullets(['There is no stock to buy and nothing to pay upfront. A product is only made when a member orders it.','Totality is the seller. We take the payment, deal with the supplier, and handle refunds and problems with an order.','Prices from overseas suppliers are converted to Australian dollars at the day\'s rate.','You can change a price, or take a product out of your shop, at any time.'])
story+=[Spacer(1,10),Paragraph('Totality 360 Pty Ltd, totality360.com.au',SM)]
doc=SimpleDocTemplate('Totality-How-Merch-Works.pdf',pagesize=A4,leftMargin=22*mm,rightMargin=22*mm,topMargin=20*mm,bottomMargin=18*mm,title='How merch works on Totality',author='Totality 360')
doc.build(story)
print(split(price,cost,post),split(price,cost,post,True))
