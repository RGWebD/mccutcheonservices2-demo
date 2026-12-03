# Business facts. Sources in ../notes.md. Never add a fact here without a source.
BASE = "https://rgwebd.github.io/mccutcheonservices2-demo/"
BIZ = dict(
    name="McCutcheon Services, LLC.",
    short="McCutcheon Services",
    tagline="Underground Utility & Excavation",
    category="Excavating contractor",
    phone="(352) 843-3665", phone_plain="352-843-3665", tel="+13528433665",
    email="Mccutcheonservicesllc@gmail.com",
    city="Ocala", region="FL", region_full="Florida",
    owner="Mark McCutcheon",
    area_line="Serving Marion, Alachua, Levy, Putnam, Flagler, Citrus, Sumter, Lake & Volusia counties",
    area_short="9 counties across Central & North Central Florida",
    cid="12753711808524810989",
    gbp="https://www.google.com/maps?cid=12753711808524810989",
    gbp_review="https://search.google.com/local/writereview?placeid=",  # unused (no place id)
    lat=29.174022, lng=-82.140464,
    facebook="https://www.facebook.com/profile.php?id=61593687506713",
    hours="Mon–Fri 6:30 AM–6:00 PM · Sat–Sun closed",
    exp="10",
    gbp_desc=("McCutcheon Services, LLC. specializes in underground utility and excavation services. "
              "We provide dependable solutions for water, sewer, electrical, drainage systems, and utility trenching. "
              "Whether it\u2019s a small residential project or underground utility work for a contractor, we take pride in "
              "quality workmanship, attention to detail, and getting the job done right."),
    mission=("McCutcheon Services provides dependable, high-quality excavation and site work services built on integrity, "
             "professionalism, and hard work. We are committed to delivering reliable results, maintaining strong relationships "
             "with contractors and property owners, and approaching every project with the same dedication to quality and "
             "customer satisfaction."),
    reviews_intro=("Our clients' satisfaction is our priority. Hear how McCutcheon Services delivers dependable excavation, trenching, "
                   "grading, drainage, and site work for builders, contractors, and property owners. We are proud to earn trust "
                   "through reliable service, quality workmanship, and results that stand the test of time."),
)

REVIEWS = [
    dict(id="michael", name="Michael Anthony", svc=["land-clearing","site-preparation","excavation"],
         text="Mark completed significant clearing & digging work at a newly acquired property. He did an outstanding job. Professional, fair and showed up when he said he would. Highly recommend."),
    dict(id="celeste", name="Celeste V.", svc=["utility-trenching","electrical-communication-trenching","water-line-trenching"],
         text="Thank you, Mark, for the excellent service. You were very conscientious and skilled. We will be recommending you to anyone who needs trenching and backhoe service."),
    dict(id="connie", name="Connie A.", svc=["utility-trenching","water-line-trenching","sewer-line-trenching","electrical-communication-trenching"],
         text="McCutcheon Services dug a 200 foot trench for underground utilities on my property. Mark showed up when scheduled and worked efficiently, completing the job before the rain hit. I will use McCutcheon Services again and highly recommend them for a skilled job well done at a fair price."),
]

PORTRAIT = {"trench-pipe","trench-sunset","trench-fence"}
PHOTOS = {  # key: (alt, caption)
 "hero-palms": ("Orange Kubota compact excavator on a cleared residential lot among palm trees in Marion County", "Lot cleared and ready"),
 "operator-field": ("An operator running a Kubota KX030-4 compact excavator on an open Central Florida tract", "Digging on open acreage"),
 "trench-pipe": ("Long open utility trench cut through sandy Florida soil with the excavator at the far end", "A long utility run, dug straight"),
 "driveway-sunset": ("Freshly graded dirt drive at sunset with the compact excavator parked at the tree line", "Graded at sundown"),
 "dirt-grade": ("Compact excavator with dozer blade on a freshly graded dirt pad in the woods", "Blade work on a building pad"),
 "trailer": ("Kubota compact excavator chained down on McCutcheon Services' flatbed equipment trailer", "Loaded and headed to the job"),
 "yard-machine": ("Compact excavator parked on a smooth graded yard between palms and a fence line", "Finish grade around the palms"),
 "trench-sunset": ("Open trench running across a lawn toward the excavator and tree line at sunset", "Trench open at golden hour"),
 "trench-fence": ("Excavator arm digging a trench alongside a fence next to a house", "Tight work along a fence"),
 "yard-wide": ("Wide view of a cleared and graded backyard with the compact excavator and palm trunks", "Cleared, graded, clean"),
}
