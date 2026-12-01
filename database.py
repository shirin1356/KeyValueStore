#Name: Shirin Vahabi
#EUID: sv2375
#Date: 11/25/2026
#Professor: Dr. Hochstetler
#Subject: Build a database


import time


#create an empty list to store keys & values
database = []

#store keys and their expiration times
expiration = []

#store hash names, fields and values
hashes = []

#store list names and their values
lists = []

#check whether a transaction is active
transaction = False

#store a copy of the database before a transaction
backup = []

#store a copy of the hashes before a transaction
hashes_backup = []

#store a copy of the lists before a transaction
lists_backup = []

#store a copy of the expiration list before a transaction
expiration_backup = []


#read saved data when program starts
#"r" open the file in read mode
try:
    with open("data.db", "r") as file:

        #read each saved record from the file
        for line in file:
            command = line.split()

            #recover the saved key and value
            if command[0] == "SET":
                key = command[1]
                value = command[2]
                found = False

                #search for the key in the database
                for item in database:

                    #if the key exists, update its value
                    if item[0] == key:
                        item[1] = value
                        found = True
                        break

                #if the key does not exist, add it
                if not found:
                    database.append([key, value])


                #remove the old expiration time for this key
                for item in expiration:
                    if item[0] == key:
                        expiration.remove(item)
                        break



            #recover the saved deletion command
            elif command[0] == "DEL":
                key = command[1]

                #search for the key in the database
                for item in database:

                    #if the key exists, remove it
                    if item[0] == key:
                        database.remove(item)
                        break


                #remove the expiration time for the deleted key
                for item in expiration:
                    if item[0] == key:
                        expiration.remove(item)
                        break

            #recover the saved expiration time
            elif command[0] == "EXPIRE":
                key = command[1]
                expire_time = float(command[2])

                #remove the previous expiration time if it exists
                for item in expiration:
                    if item[0] == key:
                        expiration.remove(item)
                        break

                expiration.append([key, expire_time])


            #recover the saved hash data
            elif command[0] == "HSET":
                name = command[1]
                key = command[2]
                value = command[3]
                found = False

                #search for the hash name and field
                for item in hashes:
                    if item[0] == name and item[1] == key:
                        item[2] = value
                        found = True
                        break

                #if the field does not exist, add it
                if not found:
                    hashes.append([name, key, value])



            #recover saved list data
            elif command[0] == "LPUSH" or command[0] == "RPUSH":
                key = command[1]
                value = command[2]
                found = False

                #search for the list
                for item in lists:
                    if item[0] == key:

                        #add the value to the beginning or end
                        if command[0] == "LPUSH":
                            item[1].insert(0, value)
                        else:
                            item[1].append(value)

                        found = True
                        break

                #if the list does not exist, create it
                if not found:
                    lists.append([key, [value]])


            #recover the saved LPOP command
            elif command[0] == "LPOP":
                key = command[1]

                #search for the list and remove the first value
                for item in lists:
                    if item[0] == key and item[1]:
                        item[1].pop(0)
                        break



            #clear all previous data and expiration times
            elif command[0] == "FLUSHDB":
                database.clear()
                expiration.clear()
                hashes.clear()
                lists.clear()



#if the file does not exist, start with an empty database
except FileNotFoundError:
    pass



#keep the program running till user enters EXIT
while True:
    #stop the program when there is no more input
    try:
        command = input().split()
    except EOFError:
        break

    #skip empty input
    if not command:
        continue


  #check for expired keys
    for entry in expiration[:]:

        #if expiration time has passed, remove the key
        if time.time() >= entry[1]:

            #search for expired key in database
            for item in database:
                if item[0] == entry[0]:
                    database.remove(item)
                    break

            expiration.remove(entry)

    #store a new key-value pair or update an existing value
    if command[0] == "SET":
        key = command[1]
        value = command[2]
        found = False



    #store a new key-value pair
    #or update an existing value
    if command[0] == "SET":
        key = command[1]
        value = command[2]

        found = False

        #search for the key in database
        for item in database:

            #if the key exists, replace its old value
            if item[0] == key:
                item[1] = value
                found = True
                break

        #if the key does not exist, add it to the database
        if not found:
            database.append([key, value])


        #remove old expiration time for this key
        for item in expiration:
            if item[0] == key:
                expiration.remove(item)
                break
       

        #open the file in append mode & save the key & value
        #data.db is the storage file
        # "a" means append
        #save the command, key, value with file.write()
        #save data only when there is no active transaction
        if not transaction:
            with open("data.db", "a") as file:
                file.write("SET " + key + " " + value + "\n")
        print("OK")


    #retrieve the value of a given key
    elif command[0] == "GET":
        key = command[1]
        found = False


        #search the database to find the key
        for item in database:

            #if the key is found, display its value
            if item[0] == key:
                print(item[1])
                found = True
                break


        #if the key does not exist, display an empty response
        if not found:
            print("")



    #delete a key and its value from the database
    elif command[0] == "DEL":
        key = command[1]
        found = False

        #search for the key in the database
        for item in database:

            #if the key exists, remove it
            if item[0] == key:
                database.remove(item)
                found = True
                break

        #if the key was deleted, save DEL command
        if found:

            #remove the expiration time for deleted key
            for item in expiration:
                if item[0] == key:
                    expiration.remove(item)
                    break
            
                
            #save data only when there is no active transaction
            if not transaction:
                with open("data.db", "a") as file:
                    file.write("DEL " + key + "\n")

            print("1")

        #if the key does not exist, display 0
        else:
            print("0")    


    #check if a key exists in the database
    elif command[0] == "EXISTS":
        key = command[1]
        found = False

        #search for the key in the database
        for item in database:

            #if the key exists, mark it as found
            if item[0] == key:
                found = True
                break

        #display 1 if the key exists, otherwise display 0
        if found:
            print("1")
        else:
            print("0")


    #store multiple key-value pairs
    elif command[0] == "MSET":

        #read each key and value from the command
        for i in range(1, len(command), 2):
            key = command[i]
            value = command[i + 1]
            found = False

            #search for the key in the database
            for item in database:

                #if the key exists, update its value
                if item[0] == key:
                    item[1] = value
                    found = True
                    break

            #if the key does not exist, add it
            if not found:
                database.append([key, value])


            #remove old expiration time for this key
            for item in expiration:
                if item[0] == key:
                    expiration.remove(item)
                    break


            #save each key and value to the file
            #save data only when there is no active transaction
            if not transaction:
                with open("data.db", "a") as file:
                    file.write("SET " + key + " " + value + "\n")

        print("OK")


    #retrieve the values of multiple keys
    elif command[0] == "MGET":

        #go through each requested key
        for key in command[1:]:
            found = False

            #search for the key in the database
            for item in database:

                #if the key exists, display its value
                if item[0] == key:
                    print(item[1])
                    found = True
                    break

            #if the key does not exist, display NULL
            if not found:
                print("")


    #set an expiration time for a key
    elif command[0] == "EXPIRE":
        key = command[1]
        seconds = int(command[2])
        found = False

        #search for the key in the database
        for item in database:
            if item[0] == key:
                found = True
                break

        #if the key exists, set its expiration time
        if found:
            expire_time = time.time() + seconds

            #remove the previous expiration time if it exists
            for item in expiration:
                if item[0] == key:
                    expiration.remove(item)
                    break

            expiration.append([key, expire_time])

            #save the expiration time to the file
            #save data only when there is no active transaction
            if not transaction:
                with open("data.db", "a") as file:
                    file.write("EXPIRE " + key + " " + str(expire_time) + "\n")

            print("1")

        #if the key does not exist, display 0
        else:
            print("0")


    #display the remaining expiration time for a key
    elif command[0] == "TTL":
        key = command[1]
        found = False
        remaining = -1

        #search for the key in the database
        for item in database:
            if item[0] == key:
                found = True
                break

        #if the key exists, check its expiration time
        if found:
            for item in expiration:
                if item[0] == key:
                    remaining = int(item[1] - time.time())
                    break

            print(remaining)

        #if the key does not exist, display -2
        else:
            print("-2")


    #retrieve keys within the given range
    elif command[0] == "RANGE":
        start = command[1].strip('"')
        end = command[2].strip('"')
        keys = []

        #search for keys within the given range
        for item in database:
            if (start == "" or start <= item[0]) and (end == "" or item[0] <= end):
                keys.append(item[0])

        #sort and display the keys
        for key in sorted(keys):
            print(key)

        print ("END")


    #start a new transaction
    elif command[0] == "BEGIN":

        #if there is no active transaction, save a copy of the data
        if not transaction:
            backup = [item[:] for item in database]
            expiration_backup = [item[:] for item in expiration]
            hashes_backup = [item[:] for item in hashes]
            lists_backup = [[item[0], item[1][:]] for item in lists]
            transaction = True
            print("OK")

        #if a transaction is already active, display an error
        else:
            print("ERROR")



    #save the transaction changes to the file
    elif command[0] == "COMMIT":

        #check if a transaction is active
        if transaction:
            with open("data.db", "a") as file:

                #remove the previous database state
                file.write("FLUSHDB\n")

                #save all current keys and values
                for item in database:
                    file.write("SET " + item[0] + " " + item[1] + "\n")

                #save all current expiration times
                for item in expiration:
                    file.write("EXPIRE " + item[0] + " " + str(item[1]) + "\n")


                #save all current hash data
                for item in hashes:
                    file.write("HSET " + item[0] + " " + item[1] + " " + item[2] + "\n")


                #save all current list data
                for item in lists:
                    for value in item[1]:
                        file.write("RPUSH " + item[0] + " " + value + "\n")

                    
            transaction = False
            print("OK")

        #if there is no active transaction, display an error
        else:
            print("ERROR")



    #cancel the transaction and restore the original data
    elif command[0] == "ABORT":

        #if a transaction is active, restore the saved data
        if transaction:
            database = backup
            expiration = expiration_backup
            hashes = hashes_backup
            lists = lists_backup
            transaction = False
            print("OK")

        #if there is no active transaction, display an error
        else:
            print("ERROR")



    #store a field and its value in a hash
    elif command[0] == "HSET":
        name = command[1]
        key = command[2]
        value = command[3]
        found = False

        #search for the hash name and field
        for item in hashes:
            if item[0] == name and item[1] == key:
                item[2] = value
                found = True
                break

        #if the field does not exist, add it
        if not found:
            hashes.append([name, key, value])

        #save data only when there is no active transaction
        if not transaction:
            with open("data.db", "a") as file:
                file.write("HSET " + name + " " + key + " " + value + "\n")

        print("OK")



    #retrieve the value of a field in a hash
    elif command[0] == "HGET":
        name = command[1]
        key = command[2]
        found = False

        #search for the hash name and field
        for item in hashes:
            if item[0] == name and item[1] == key:
                print(item[2])
                found = True
                break

        #if the field does not exist, display NULL
        if not found:
            print("NULL")


    #retrieve all fields and values in a hash
    elif command[0] == "HGETALL":
        name = command[1]

        #search for all fields belonging to the hash
        for item in hashes:

            #if the hash name matches, display the field and value
            if item[0] == name:
                print(item[1], item[2])



    #add a value to the beginning of a list
    elif command[0] == "LPUSH":
        key = command[1]
        value = command[2]
        found = False

        #search for the list
        for item in lists:
            if item[0] == key:
                item[1].insert(0, value)
                found = True
                break

        #if the list does not exist, create it
        if not found:
            lists.append([key, [value]])

        #save data only when there is no active transaction
        if not transaction:
            with open("data.db", "a") as file:
                file.write("LPUSH " + key + " " + value + "\n")

        print("OK")



    #add a value to the end of a list
    elif command[0] == "RPUSH":
        key = command[1]
        value = command[2]
        found = False

        #search for the list
        for item in lists:
            if item[0] == key:
                item[1].append(value)
                found = True
                break

        #if the list does not exist, create it
        if not found:
            lists.append([key, [value]])

        #save data only when there is no active transaction
        if not transaction:
            with open("data.db", "a") as file:
                file.write("RPUSH " + key + " " + value + "\n")

        print("OK")



    #retrieve elements within the given range
    elif command[0] == "LRANGE":
        key = command[1]
        start = int(command[2])
        stop = int(command[3])
        found = False

        #search for the list
        for item in lists:
            if item[0] == key:

                #if stop is -1, display elements to the end
                if stop == -1:
                    values = item[1][start:]
                else:
                    values = item[1][start:stop + 1]

                #display the selected values
                for value in values:
                    print(value)

                found = True
                break

        #if the list does not exist, display NULL
        if not found:
            print("NULL")


    #remove and return the first value from a list
    elif command[0] == "LPOP":
        key = command[1]
        found = False

        #search for the list
        for item in lists:
            if item[0] == key and item[1]:
                value = item[1].pop(0)
                print(value)
                found = True
                break

        #if a value was removed, save the command
        if found:
            if not transaction:
                with open("data.db", "a") as file:
                    file.write("LPOP " + key + "\n")
        else:
            print("NULL")



    #increase the numeric value by 1
    elif command[0] == "INCR":
        key = command[1]
        found = False
        value = 1

        #search for the key in the database
        for item in database:
            if item[0] == key:
                value = int(item[1]) + 1
                item[1] = str(value)
                found = True
                break

        #if the key does not exist, create it with value 1
        if not found:
            database.append([key, str(value)])

        #save data only when there is no active transaction
        if not transaction:
            with open("data.db", "a") as file:
                file.write("SET " + key + " " + str(value) + "\n")

            #save the existing expiration time if there is one
            for item in expiration:
                if item[0] == key:
                    with open("data.db", "a") as file:
                        file.write("EXPIRE " + key + " " + str(item[1]) + "\n")
                    break

        print(value)


    #decrease the numeric value by 1
    elif command[0] == "DECR":
        key = command[1]
        found = False
        value = -1

        #search for the key in the database
        for item in database:
            if item[0] == key:
                value = int(item[1]) - 1
                item[1] = str(value)
                found = True
                break

        #if the key does not exist, create it with value -1
        if not found:
            database.append([key, str(value)])

        #save data only when there is no active transaction
        if not transaction:
            with open("data.db", "a") as file:
                file.write("SET " + key + " " + str(value) + "\n")

            #save the existing expiration time if there is one
            for item in expiration:
                if item[0] == key:
                    with open("data.db", "a") as file:
                        file.write("EXPIRE " + key + " " + str(item[1]) + "\n")
                    break

        print(value)



    #delete all stored data
    elif command[0] == "FLUSHDB":
        database.clear()
        expiration.clear()
        hashes.clear()
        lists.clear()

        #save data only when there is no active transaction
        if not transaction:
            with open("data.db", "a") as file:
                file.write("FLUSHDB\n")

        print("OK")


    #stop loop & close the program
    elif command[0] == "EXIT":
        break



