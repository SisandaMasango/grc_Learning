def cuboid_volume(l):
    return (l*l*l)

if __name__ == "__main__":
    length = [2,1.1, -2.5, 2j, 'two']
    for i in range(len(length)):
        print ("The volume of cuboid:",cuboid_volume(length[i]))
