import json
import socket
import threading
import pickle
from dataclasses import fields
import math
import requests
import random
import os
import AsyncMessages
import hashlib
from tcp_by_size import send_with_size, recv_by_size
from TCP_AES import send_with_AES, recv_with_AES
import secrets

As = None
Users = None
coordinents = []
coordinents_famous = []
coordinents_israel = []
already_used = set()
PEPPER = 'HelloPepperebhsdj'
IV = 'hefuhrgjhsdfirps'

def hashing_for_sign_up(data):
    global PEPPER
    salt = os.urandom(16)
    salted_pass = data.encode() + salt + PEPPER.encode()
    sha = hashlib.sha256()
    sha.update(salted_pass)
    return sha.hexdigest(), salt

def hash(password,salt):
    global PEPPER
    salted_pass = password.encode() + salt + PEPPER.encode()
    sha = hashlib.sha256()
    sha.update(salted_pass)
    return sha.hexdigest()

class Player:
    def __init__(self, name, hash_pass, salt, status='offline'):
        self.name = name
        self.hash_pass = hash_pass
        self.status = status
        self.mode = ''
        self.salt = salt


def calculate_score(player_lat, player_lon, actual_lat, actual_lon):
    earth_radius = 6371.0
    player_lat_radian = math.radians(player_lat)
    player_lon_radian = math.radians(player_lon)
    lat_differnce = math.radians(actual_lat - player_lat)
    lon_differnce = math.radians(actual_lon - player_lon)
    actual_lat_radian = math.radians(actual_lat)
    a = math.sin(lat_differnce / 2)**2 + math.cos(player_lat_radian) * math.cos(actual_lat_radian) * math.sin(lon_differnce / 2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    distance_km = earth_radius * c
    return distance_km



def generate_large_prime():
    p_hex = """
        FFFFFFFF FFFFFFFF C90FDAA2 2168C234 C4C6628B 80DC1CD1
        29024E08 8A67CC74 020BBEA6 3B139B22 514A0879 8E3404DD
        EF9519B3 CD3A431B 302B0A6D F25F1437 4FE1356D 6D51C245
        E485B576 625E7EC6 F44C42E9 A637ED6B 0BFF5CB6 F406B7ED
        EE386BFB 5A899FA5 AE9F2411 7C4B1FE6 49286651 ECE65381
        FFFFFFFF FFFFFFFF
    """.replace('\n', '').replace(' ', '')
    return int(p_hex, 16)


def DiffieHellman(s:socket.socket):
    p = generate_large_prime()
    g = 5
    send_with_size(s,f'DIFHEL|{str(p)}|{str(g)}')
    a = secrets.randbelow(p-2)+1
    A = pow(g,a,p)
    send_with_size(s,f'DIFHEL|{str(A)}')
    data = recv_by_size(s).decode('utf-8')
    splited_data = data.split('|')
    B = int(splited_data[1])
    key = pow(B, a, p)
    shared_secret_bytes = key.to_bytes((key.bit_length() + 7) // 8, 'big')
    return hashlib.sha256(shared_secret_bytes).digest()


def pick_coords():
    global coordinents
    global already_used
    num = random.randint(0,142)
    coords = coordinents[num]
    while num in already_used:
        num = random.randint(0, 142)
        coords = coordinents[num]
    already_used.add(num)
    return coords

def pick_coords_famousplaces():
    global coordinents_famous
    global already_used
    num = random.randint(0,25)
    coords = coordinents_famous[num]
    while num in already_used:
        num = random.randint(0, 25)
        coords = coordinents_famous[num]
    already_used.add(num)
    return coords

def pick_coords_israel():
    global coordinents_israel
    global already_used
    num = random.randint(0,15)
    coords = coordinents_israel[num]
    while num in already_used:
        num = random.randint(0, 15)
        coords = coordinents_israel[num]
    already_used.add(num)
    return coords

def handle_client(cli_socket, ip):
    global AM
    global Users
    global IV
    global online_users
    DiffieHellmanKey = DiffieHellman(cli_socket)
    while True:
        try:
            cli_socket.settimeout(1)
            data = recv_with_AES(cli_socket, DiffieHellmanKey, IV).decode('utf-8')
            print(data)
            code = data[:6]
            data = data[7:]
            data = data.split('|')
            if code == 'SIGNUP':
                if data[0] in Users.keys():
                    send_with_AES(cli_socket,'SIGNNO|', DiffieHellmanKey, IV)
                    return
                else:
                    hashed, salt = hashing_for_sign_up(data[1])
                    Users[data[0]] = (Player(data[0], hashed, salt))
                    send_with_AES(cli_socket,'SIGNOK|', DiffieHellmanKey, IV)
                    with open('users.pkl', 'wb') as file:
                        pickle.dump(Users, file)
                    return
            elif code == 'LOGIN_':
                try:
                    username = data[0]
                    val = Users[username]
                    if username in As.sock_by_user.keys():
                            send_with_AES(cli_socket, 'LOGINR|ARC', DiffieHellmanKey, IV)
                            return
                    elif val.hash_pass == hash(data[1],val.salt):
                        send_with_AES(cli_socket, 'LOGINR|Ok', DiffieHellmanKey, IV)
                        As.add_new_socket(cli_socket)
                        As.sock_by_user[username] = cli_socket
                    else:
                        send_with_AES(cli_socket, 'LOGINR|', DiffieHellmanKey, IV)
                        return
                except BaseException as e:
                    print(e)
                    send_with_AES(cli_socket, 'LOGINR|', DiffieHellmanKey, IV)
            elif code == 'STARSE':
                temp_coords = pick_coords()
                As.put_msg_in_async_msgs(f'LATLON|{temp_coords['lat']}|{temp_coords['lon']}',cli_socket)
            elif code == 'STARSF':
                print('ldldf')
                temp_coords = pick_coords_famousplaces()
                As.put_msg_in_async_msgs(f'LATLON|{temp_coords['lat']}|{temp_coords['lon']}',cli_socket)
            elif code == 'STARSI':
                temp_coords = pick_coords_israel()
                As.put_msg_in_async_msgs(f'LATLON|{temp_coords['lat']}|{temp_coords['lon']}',cli_socket)
            elif code == 'GUESS_':
                score = calculate_score(float(data[0]), float(data[1]), float(temp_coords['lat']), float(temp_coords['lon']))
                send_with_AES(cli_socket,f'SCORES|{score}', DiffieHellmanKey, IV)
        except socket.timeout:
            if cli_socket in As.async_msgs.keys():
                msgs = As.get_async_messages_to_send(cli_socket)
                for i in msgs:
                    print(i)
                    send_with_AES(cli_socket, i, DiffieHellmanKey, IV)
        except ConnectionResetError as e:
            print("Error, socket closed unexpectedly, leaving")
            As.delete_socket(cli_socket)
            del As.sock_by_user[username]
            del online_users[cli_socket]
            for i in As.async_msgs.keys():
                for g in As.sock_by_user.keys():
                    users += f'{g}|'
                if online_users[i][0] == 'DH':
                    send_with_AES(i, f'NEWDIS|{username}|{users}'[:-1], online_users[i][1], IV)
                else:
                    send_with_AES(i, f'NEWDIS|{username}|{users}'[:-1], online_users[i][2], IV)
                users = ''
            cli_socket.close()
            return
        except KeyError as e:
                send_with_AES(cli_socket, 'ERRORR|The user you chose disconnected', DiffieHellmanKey,IV)



def main():
    global As
    global Users
    global coordinents
    global coordinents_famous
    global coordinents_israel
    with open('verified_coords.json', 'r') as file:
        coordinents = json.load(file)

    with open('famous_places_coords_only.json', 'r') as file:
        coordinents_famous = json.load(file)

    with open('israel_places_coords_only.json', 'r') as file:
        coordinents_israel = json.load(file)

    As = AsyncMessages.AsyncMessages()
    if os.path.isfile('users.pkl'):
        with open('users.pkl', 'rb') as file:
            Users = pickle.load(file)
    else:
        Users = {}

    threads = []
    srv_sock = socket.socket()

    srv_sock.bind(('127.0.0.1', 33445))

    srv_sock.listen(20)

    # next line release the port
    srv_sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    i = 1
    while True:
        print('\nMain thread: before accepting ...')
        cli_sock, addr = srv_sock.accept()
        t = threading.Thread(target=handle_client, args=(cli_sock, addr))
        t.start()
        i += 1
        threads.append(t)
        if i > 100000000:  # for tests change it to 4
            print('\nMain thread: going down for maintenance')
            break

    all_to_die = True
    print('Main thread: waiting to all clients to die')
    for t in threads:
        t.join()
    srv_sock.close()
    print('Bye ..')




if __name__ == '__main__':
    main()