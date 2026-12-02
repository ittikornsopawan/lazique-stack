import sys; sys.path.insert(0,'shipping')
from fee import shipping_fee as f
cases=[("FR-01","500 free",(500,"Chiang Mai",1),0),("FR-01","499.99 not free",(499.99,"Chiang Mai",1),60),
("FR-01","900 free Bangkok",(900,"Bangkok",1),0),
("FR-02","BKK 40",(100,"Bangkok",1),40),("FR-02","other 60",(100,"Chiang Mai",1),60),
("FR-03","remote paid",(100,"Yala",1),110),("FR-03","remote free order",(900,"Yala",1),50),
("FR-04","5kg no add",(900,"Bangkok",5),0),("FR-04","5.1kg ->10",(900,"Bangkok",5.1),10),
("FR-04","6kg ->10",(900,"Bangkok",6),10),("FR-04","7.5kg ->30",(900,"Bangkok",7.5),30),
("FR-04","combined",(100,"Pattani",8),60+50+30)]
bad=0
for fr,n,a,e in cases:
    g=f(*a); ok=g==e; bad+=not ok; print(fr,n,a,"expected",e,"got",g,"OK" if ok else "FAIL")
print("FAILURES:",bad)
