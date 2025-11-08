class Node:
    pertanyaan = None
    yaNode = None
    tidakNode = None
    kesimpulan = None

    def __init__(self, pertanyaan=None, yaNode=None, tidakNode=None, kesimpulan=None):
        self.pertanyaan = pertanyaan
        self.yaNode = yaNode
        self.tidakNode = tidakNode
        self.kesimpulan = kesimpulan




class Tree():
    def __init__(self):
        self.buildTree()


    def buildTree(self):

        node3222 = Node(kesimpulan="React")
        node3221 = Node(kesimpulan="Angular")
        node322 = Node(pertanyaan="Apakah deklarasi nya ketat (strict declaration)?", yaNode=node3221, tidakNode=node3222)
        node321 = Node(kesimpulan="Vue")
        node32 = Node(pertanyaan="Apakah mudah dipelajari?", yaNode=node321, tidakNode=node322)

        node31222 = Node(kesimpulan="Java + XML")
        node31221 = Node(kesimpulan="Kotlin + Jetpack Compose")
        node3122 = Node(pertanyaan="Apakah menggunakan teknologi terbaru?", yaNode=node31221, tidakNode=node31222)
        node3121 = Node(kesimpulan="Swift")
        node312 = Node(pertanyaan="Apakah bisa digunakan di IOS", yaNode=node3121, tidakNode=node3122)
        node3112 = Node(kesimpulan="Flutter")
        node3111 = Node(kesimpulan="Ionic")
        node311 = Node(pertanyaan="Apakah support hybrid?", yaNode=node3111, tidakNode=node3112)
        node31 = Node(pertanyaan="Apakah bisa cross platform?", yaNode=node311, tidakNode=node312)
        node3 = Node(pertanyaan="Apakah di implement di device native?", yaNode=node31, tidakNode=node32)

        
        node2222 = Node(kesimpulan="C#")
        node2221 = Node(kesimpulan="Java")
        node222 = Node(pertanyaan="Apakah mempunyai big community?", yaNode=node2221, tidakNode=node2222)
        node2212 = Node(kesimpulan="PHP")
        node2211 = Node(kesimpulan="Python")
        node221 = Node(pertanyaan="Apakah untuk kebutuhan Analysis Data?", yaNode=node2211, tidakNode=node2212)
        node22 = Node(pertanyaan="Apakah termasuk interpreter?", yaNode=node221, tidakNode=node222)

        node21122 = Node(kesimpulan="C++")
        node21121 = Node(kesimpulan="Rust")
        node2112 = Node(pertanyaan="Apakah punya auto manajement memori?", yaNode=node21121, tidakNode=node21122)
        node21112 = Node(kesimpulan="Golang")
        node21111 = Node(kesimpulan="Node Js")
        node2111 = Node(pertanyaan="Apakah punya auto garbage collection?", yaNode=node21111, tidakNode=node21112)
        node212 = Node(kesimpulan="C")
        node211 = Node(pertanyaan="Apakah punya garbage collector?", yaNode=node2111, tidakNode=node2112)
        node21 = Node(pertanyaan="Apakah support OOP?", yaNode=node211, tidakNode=node212)
        node2 = Node(pertanyaan="Apakah low latency?", yaNode=node21, tidakNode=node22)
        node1 = Node(pertanyaan="Apakah ingin ke backend?", yaNode=node2, tidakNode=node3)

        currNode = node1

        while(currNode.kesimpulan is None):
            print(currNode.pertanyaan)
            jawaban = input("Jawab (y/n): ")

            if(jawaban == "y"):
                currNode = currNode.yaNode
            else:
                currNode = currNode.tidakNode

        print("Bahasa yang direkomendasikan: " + currNode.kesimpulan)