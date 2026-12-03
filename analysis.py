from pathlib import Path
from urllib.request import urlretrieve
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import geopandas as gpd
BASE='https://orca.casa.ucl.ac.uk/~jreades/data/'
HOUSING='https://assets.publishing.service.gov.uk/media/6a0dcbb05c3c79da61662e38/LiveTable100.ods'
INNER=['City of London','Camden','Hackney','Hammersmith and Fulham','Haringey','Islington','Kensington and Chelsea','Lambeth','Lewisham','Newham','Southwark','Tower Hamlets','Wandsworth','Westminster']
def fetch(name,url):
    p=Path('data')/name
    p.parent.mkdir(exist_ok=True)
    if not p.exists():
        tmp=p.with_suffix(p.suffix+'.part')
        urlretrieve(url,tmp); tmp.replace(p)
    return p

def prepare(df):
    active=df[df.number_of_reviews_ltm>0].copy()
    entire=active[active.room_type=='Entire home/apt'].copy()
    stay=entire.minimum_nights.fillna(3).clip(3,30)
    for rate in [70,50,30]:
        entire[f'nights_{rate}']=(entire.number_of_reviews_ltm/(rate/100)*stay).clip(upper=255.5)
    entire['over90']=entire.nights_50>90
    # Portfolio count from full snapshot, not just active listings.
    portfolio=df[df.room_type=='Entire home/apt'].groupby('host_id').id.nunique()
    pros=set(portfolio[portfolio>=2].index)|set(entire.loc[entire.over90,'host_id'].dropna())
    entire['professional']=entire.host_id.isin(pros)
    return active,entire,pros

def load(year=2025):
    name='20260917-London-listings.csv'
    p=Path('data')/name
    if not p.exists(): p=fetch(name+'.gz',BASE+name+'.gz')
    df=pd.read_csv(p,low_memory=False)
    active,entire,pros=prepare(df)
    t=pd.read_excel(fetch('LiveTable100.ods',HOUSING),engine='odf',sheet_name=str(year),header=4)
    t.columns=t.columns.astype(str).str.strip()
    total=float(t.loc[t.Area.astype(str).str.strip().eq('London boroughs'),'Total'].iloc[0])
    b=t[t['New ONS code'].astype(str).str.startswith('E09')][['Area','Total']].copy()
    b.Area=b.Area.str.strip(); b.Total=pd.to_numeric(b.Total,errors='raise')
    b=b.rename(columns={'Area':'borough','Total':'dwellings'})
    return df,active,entire,pros,total,b

def occupancy(e):
    rows=[]
    for label,col in [('70% review rate','nights_70'),('50% review rate (central)','nights_50'),('30% review rate','nights_30'),('Inside Airbnb estimate','estimated_occupancy_l365d')]:
        valid=e[col].notna(); n=int((e[col]>90).sum())
        rows.append((label,n,n/len(e),int((~valid).sum())))
    return pd.DataFrame(rows,columns=['model','homes','share','missing'])

def borough_table(e,b):
    x=e.groupby('neighbourhood_cleansed').agg(homes=('id','size'),professional=('professional','sum')).rename_axis('borough').reset_index()
    x=b.merge(x,on='borough',how='outer',validate='one_to_one')
    if x.dwellings.isna().any(): raise ValueError('Unmatched boroughs: '+str(x.loc[x.dwellings.isna(),'borough'].tolist()))
    x[['homes','professional']]=x[['homes','professional']].fillna(0)
    x=x.sort_values('homes',ascending=False)
    x['share_homes']=x.homes/x.dwellings; x['share_professional']=x.professional/x.homes.replace(0,np.nan)
    return x

def spatial(e):
    valid=e.dropna(subset=['longitude','latitude'])
    pts=gpd.GeoDataFrame(valid,geometry=gpd.points_from_xy(valid.longitude,valid.latitude),crs=4326).to_crs(27700)
    centre=gpd.GeoSeries(gpd.points_from_xy([-0.1278],[51.5074]),crs=4326).to_crs(27700).iloc[0]
    return pts,centre,pts.distance(centre)/1000

def figure3(t):
    fig,ax=plt.subplots(figsize=(9,3.5)); ax.barh(t.model,t.share,color=['#9DC3E6','#2E75B6','#9DC3E6','#9DC3E6']); ax.invert_yaxis()
    for i,r in t.iterrows(): ax.text(r.share+.008,i,f'{r.share:.0%} ({r.homes:,} homes)',va='center')
    ax.set_xlim(0,max(.5,t.share.max()+.18)); ax.xaxis.set_major_formatter(PercentFormatter(1)); ax.set_xlabel('Share of active entire homes estimated above 90 nights'); ax.spines[['top','right']].set_visible(False); fig.tight_layout(); return fig

def figure2(t):
    top=t.head(12).copy(); rest=t.iloc[12:]; sums=rest[['homes','professional','dwellings']].sum(); top=pd.concat([top,pd.DataFrame([dict(sums,borough=f'Other {len(rest)} boroughs')])],ignore_index=True)
    fig,ax=plt.subplots(figsize=(12,7)); ax.barh(top.borough,top.professional,color='#ED7D31',label='Professional host'); ax.barh(top.borough,top.homes-top.professional,left=top.professional,color='#D9D9D9',label='Other host'); ax.invert_yaxis()
    for i,r in top.iterrows(): ax.text(r.homes+60,i,f'{r.homes:,.0f} · {r.homes/r.dwellings:.1%} of homes · {r.professional/r.homes:.0%} professional',va='center',fontsize=8)
    ax.set_xlim(0,top.homes.max()*1.65); ax.legend(loc='lower right'); ax.set_xlabel('Active entire homes'); ax.spines[['top','right']].set_visible(False); fig.tight_layout(); return fig

def figure1(pts,centre,dist,boundaries=None):
    if boundaries is None: boundaries=gpd.read_file(fetch('London-neighbourhoods.geojson',BASE+'London-neighbourhoods.geojson')).to_crs(27700)
    boundaries=boundaries.to_crs(27700)
    fig,(ax,b)=plt.subplots(1,2,figsize=(11,5),gridspec_kw={'width_ratios':[1.3,1]}); boundaries.boundary.plot(ax=ax,color='grey',linewidth=.4)
    hb=ax.hexbin(pts.geometry.x,pts.geometry.y,gridsize=60,bins='log',cmap='Blues',mincnt=1); fig.colorbar(hb,ax=ax,label='Homes per hexagon (log scale)',shrink=.7)
    for km in [5,10]:
        gpd.GeoSeries([centre.buffer(km*1000)],crs=27700).boundary.plot(ax=ax,color='black',linestyle='--',linewidth=.8); ax.text(centre.x+km*1000,centre.y,f'{km} km',fontsize=8)
    xmin,xmax=ax.get_xlim(); ymin,ymax=ax.get_ylim(); x=xmin+.06*(xmax-xmin); y=ymin+.06*(ymax-ymin); ax.plot([x,x+10000],[y,y],color='black'); ax.text(x+5000,y,'10 km',ha='center',va='bottom'); ax.annotate('N',xy=(.93,.94),xytext=(.93,.80),xycoords='axes fraction',ha='center',arrowprops={'arrowstyle':'->'}); ax.set_axis_off(); ax.set_aspect('equal')
    d=np.sort(dist); b.plot(d,np.arange(1,len(d)+1)/len(d),color='#2E75B6');
    for km in [5,10]:
        s=(dist<=km).mean(); b.scatter(km,s); b.annotate(f'{s:.1%} within {km} km',(km,s),xytext=(5,-15),textcoords='offset points')
    b.set(xlim=(0,30),ylim=(0,1.05),xlabel='Distance from Charing Cross (km)',ylabel='Cumulative share'); b.yaxis.set_major_formatter(PercentFormatter(1)); fig.tight_layout(); return fig

def metrics(df,a,e,pros,total,t,dist):
    return {'All listings':len(df),'Active listings':len(a),'Active entire homes':len(e),'London dwellings':total,'Active entire share (%)':100*len(e)/total,'All listings share (%)':100*len(df)/total,'One in X active entire':total/len(e),'One in X all listings':total/len(df),'Inner London (%)':100*e.neighbourhood_cleansed.isin(INNER).mean(),'Within 5 km (%)':100*(dist<=5).mean(),'Within 10 km (%)':100*(dist<=10).mean(),'Top five boroughs (%)':100*t.homes.head(5).sum()/len(e),'Westminster':int(e.neighbourhood_cleansed.eq('Westminster').sum()),'Above 90 nights':int(e.over90.sum()),'Above 90 nights (%)':100*e.over90.mean(),'Professional accounts':len(pros),'Professional share (%)':100*e.professional.mean(),'Missing coordinates':len(e)-len(dist)}
