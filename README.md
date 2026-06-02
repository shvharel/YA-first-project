# GeoGuessr Clone – Encrypted Client-Server Game

A Python-based GeoGuessr clone with secure client-server architecture
and user authentication, built with wxPython.

## Gameplay
- Spawns the player at a random location in the world using
  Google Maps Street View API
- Player can navigate freely (look around, move)
- Guess your location by clicking on an interactive world map
- Score calculated based on geographic distance from actual location

## Security
- All client-server communication encrypted with hybrid encryption
- Diffie-Hellman (DH) key exchange for secure session establishment
- AES-256 symmetric encryption for all transmitted data

## Features
- User registration and login system
- Secure game state synchronization between client and server
- Google Maps Street View API integration
- Interactive world map for submitting guesses

## Tech Stack
- Language: Python
- GUI: wxPython
- APIs: Google Maps Street View, Google Maps World Map
- Encryption: DH + AES-256
- Networking: TCP Sockets

#Can't run because of problems with api keys
