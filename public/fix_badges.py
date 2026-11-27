import shutil
shutil.copy("index.html","index.html.backup")
c=open("index.html").read()

# 1. Give badges space
c=c.replace("padding:30px 32px 50px;", "padding:30px 32px 130px;")

# 2. Make wave smaller
c=c.replace(".hero-wave svg{width:100%; height:90px; display:block;}", ".hero-wave svg{width:100%; height:70px; display:block;}")

# 3. Make trust-row stay on top
old="""  .trust-row{
    display:flex;
    flex-wrap:wrap;
    gap:10px;
    margin-top:26px;
  }"""
new="""  .trust-row{
    display:flex;
    flex-wrap:wrap;
    gap:10px;
    margin-top:26px;
    padding-bottom:10px;
    position:relative;
    z-index:3;
  }"""
c=c.replace(old, new, 1)

# 4. Fix for tablet + phone
c=c.replace(".hero{padding:24px 22px 40px;}", ".hero{padding:24px 22px 100px;}")
c=c.replace(".hero{padding:20px 18px 34px;}", ".hero{padding:20px 18px 90px;}")

open("index.html","w").write(c)
print("Badges fixed ✅")
print("DONE ✅")
