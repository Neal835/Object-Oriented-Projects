class Location:
    def __init__(self,name,points,type):
        self.name=name
        self.type=type
        self.points=points
         
        
    def does_point_exist(self,point):
        if point in self.points:
            return True
        else:
            return False 
class Students:
    def __init__(self,name,position,speed,orientation=1,has_disability=False ):
        self.name=name
        self.position=position
        self.speed=speed
        self.orientation
        self.has_disabilty=False
    def change_position(self,direction,amount):
        if self.orientation==1:
            if direction=="forwards":
                n=self.position[0]
                m=self.position[1]
                for i in range(amount):
                    n+=1
                self.position=(n,m)
            elif direction="backwards":
                n=self.position[0]
                m=self.position[1]
                for i in range(amount):
                    n-=1
                self.position=(n,m)   
        elif self.orientation=-1:   
            if direction=="forwards":
                n=self.position[0]
                m=self.position[1]
                for i in range(amount):
                    n-=1
                self.position=(n,m)
            elif direction="backwards":
                n=self.position[0]
                m=self.position[1]
                for i in range(amount):
                    n+=1
                self.position=(n,m)
        elif self.orientation==2:
            if direction=="forwards":
                n=self.position[1]
                m=self.position[0]
                for i in range(amount):
                    n+=1
                self.position=(m,n)
            elif direction="backwards":
                n=self.position[0]
                m=self.position[1]
                for i in range(amount):
                    n-=1
                self.position=(m,n) 
        elif self.orientation==-2:
            if direction=="forwards":
                n=self.position[1]
                m=self.position[0]
                for i in range(amount):
                    n-=1
                self.position=(m,n)
            elif direction="backwards":
                n=self.position[0]
                m=self.position[1]
                for i in range(amount):
                    n+=1
                self.position=(m,n)                                   
class Map:
    def __init__(self,length,width):
        self.positions={}
        self.length=length
        self.width=width
        self.locations=[]
        self.type=type
    def add_location(self,l):
        self.locations.append(l) 
    def add_position(self):
        for i in range(self.width):
            for j in range(self.length):
                for k in range(len(self.locations)):
                    if self.locations[k].does_point_exist((i,j))==True:
                        if  len(self.locations[k].points)==1:
                            self.positions[(i,j)]=" X "
                        else:
                            m=[]
                            for l in range (len(self.locations[k].points)):
                                m.append(self.locations[k].points[l][1])
                            n=set(m)
                            if len(n)>1:
                                self.positions[(i,j)]="---"
                            else:
                                self.positions[(i,j)]=" │ "
                    elif (i,j) not in self.positions :
                        self.positions[(i,j)]=" * "
# make dictionary for self.positions
    def draw_map(self):
        for i in range(self.width):
            print("")
            for j in range(self.length):
                    print(self.positions[(i,j)],end="")

map=Map(10,10)
tree=Location("tree",[(0,0)],"obstacle")
stairs=Location("stairs",[(2,1)],"obstacle")
rock=Location("rock",[(3,2)],"obstacle")
wall=Location("wall",[(0,2),(0,3),(0,4)],"obstacle")
wall_s=Location("wall",[(1,2),(2,2)],"obstacle")
wall_t=Location("wall",[(2,3),(2,4)],"obstacle")
wall_f=Location("wall",[(2,4),(1,4)],"obstacle")
map.add_location(tree)
map.add_location(stairs)
map.add_location(rock)
map.add_location(wall)
map.add_location(wall_s)
map.add_location(wall_t)
map.add_location(wall_f)
map.add_position()
map.draw_map()

     
