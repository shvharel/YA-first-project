import math
import time
import socket
import threading
import os
from sys import argv
import wx, wx.html2
import pygame
import requests
from click import style
import tempfile
from tcp_by_size import send_with_size, recv_by_size
from TCP_AES import send_with_AES, recv_with_AES
import hashlib
import secrets
import pathlib
import json
WIDTH = 1500
HEIGHT = 800


class LobbyPanel(wx.Panel):
    def __init__(self, parent, ip):
        super().__init__(parent)

        self.settings_img = wx.Bitmap('settings.png')
        self.login_img = wx.Bitmap('login.png', wx.BITMAP_TYPE_PNG)
        self.signup_img = wx.Bitmap('signup.png')
        self.logo_img = wx.Bitmap('wayguess.png')
        self.eye_closed_img = wx.Bitmap('eyeclosed.png')
        self.eye_open_img = wx.Bitmap('eyeopen.png')
        self.friends_img = wx.Bitmap('friends.png')
        self.sound_off_img = wx.Bitmap('soundoff.png')
        self.sound_on_img = wx.Bitmap('soundon.png')
        self.store_img = wx.Bitmap('store.png')
        self.play_img = wx.Bitmap('play.png')
        self.buy_img = wx.Bitmap('buy.png')
        self.coin_img = wx.Bitmap('coin.png')
        self.earth_img = wx.Bitmap('earth.png')
        self.earthbutton_img = wx.Bitmap('earthbutton.png')
        self.famousplaces_img = wx.Bitmap('famousplaces.png')
        self.famousplacesbutton_img = wx.Bitmap('famousplacesbutton.png')
        self.guess_img = wx.Bitmap('guess.png')
        self.israel_img = wx.Bitmap('israel.png')
        self.israelbutton_img = wx.Bitmap('israelbutton.png')
        self.open_img = wx.Bitmap('openmap.png')
        self.question_mark_img = wx.Bitmap('questionmark.png')
        self.threequestionsmark_img = wx.Bitmap('threequestionmarks.png')
        self.time_img = wx.Bitmap('time.png')
        self.singleplayer_img = wx.Bitmap('singleplayer.png')
        self.multiplayer_img = wx.Bitmap('multiplayer.png')
        self.left_img = wx.Bitmap('left.png')
        self.up_img = wx.Bitmap('up.png')
        self.right_img = wx.Bitmap('right.png')
        self.down_img = wx.Bitmap('down.png')
        self.fit_img = wx.Bitmap('fit.png')
        self.continue_img = wx.Bitmap('continue.png')
        self.endgame_img = wx.Bitmap('endgame.png')
        self.rematch_img = wx.Bitmap('rematch.png')

        self.streetviewpath = 'C:\\School\\School\\YA\\Python\\Network\\Project\\pythonProject\\streetview.html'
        self.MapPath = 'C:\\School\\School\\YA\\Python\\Network\\Project\\pythonProject\\map.html'
        self.browser = wx.html2.WebView.New(self, backend=wx.html2.WebViewBackendEdge)
        self.browser2 = wx.html2.WebView.New(self,backend=wx.html2.WebViewBackendEdge)
        self.webview = wx.html2.WebView.New(self)
        self.webview.Bind(wx.html2.EVT_WEBVIEW_LOADED, self.on_map_loaded)
        self.sizer = wx.BoxSizer(wx.VERTICAL)
        self.sizer.Add(self.browser, 4, wx.EXPAND | wx.ALL, 0)
        self.sizer.Add(self.browser2, 4, wx.EXPAND | wx.ALL, 0)
        self.sizer.Add(self.webview, 4, wx.EXPAND | wx.ALL, 0)
        self.sizer.AddSpacer(160)
        self.SetSizer(self.sizer)
        #self.browser.SetMinSize((800, 700))
        self.sizer.Hide(0)
        self.sizer.Hide(1)
        self.sizer.Hide(2)
        self.is_closed_login = True
        self.is_closed_signup = True
        self.client_sock = None
        self.listener = None
        self.state = ''
        self.ip = ip
        self.IV = 'hefuhrgjhsdfirps'
        self.DiffieHellmankey = ''
        self.GeneratedDH = False
        self.username = ''
        self.lat = 0
        self.lon = 0
        self.api_key = ""
        self.user_lat = None
        self.user_lon = None
        self.score = None
        self.team1_guesses = []
        self.team2_guesses = []
        self.actual_location = None
        self.mode = ''
        self.version = ''
        self.rounds = 5
        self.real_score = 0

        self.show_score = wx.StaticText(self, label=f'Your score is: {self.real_score}!', pos=(100,600), size=(100,100))
        self.show_rounds = wx.StaticText(self, label=f'Rounds left: {self.rounds}!', pos=(100,660), size=(100,100))
        self.fit = wx.BitmapButton(self, bitmap=self.fit_img, pos=(1200,630), style=wx.NO_BORDER)
        self.endgame = wx.BitmapButton(self, bitmap=self.endgame_img, pos=(750, 400), style=wx.NO_BORDER)
        self.continue_button = wx.BitmapButton(self, bitmap=self.continue_img, pos=(500,630), style=wx.NO_BORDER)
        self.guess = wx.BitmapButton(self, bitmap=self.guess_img, pos=(1200, 630), style=wx.NO_BORDER)
        self.time = wx.StaticBitmap(self, bitmap=self.time_img, pos=(400,625))
        self.open = wx.BitmapButton(self, bitmap=self.open_img, pos=(700,625), style=wx.NO_BORDER)
        self.left = wx.BitmapButton(self, bitmap=self.left_img, pos=(950, 630), style=wx.NO_BORDER)
        self.up = wx.BitmapButton(self, bitmap=self.up_img, pos=(1050, 630), style=wx.NO_BORDER)
        self.right = wx.BitmapButton(self,bitmap=self.right_img, pos=(1150, 630), style=wx.NO_BORDER)
        self.down = wx.BitmapButton(self, bitmap=self.down_img, pos=(1250, 630), style=wx.NO_BORDER)
        self.store = wx.BitmapButton(self, bitmap=self.store_img, pos=(1400,20), style=wx.NO_BORDER)
        self.israel = wx.StaticBitmap(self, bitmap=self.israel_img, pos=(750,240))
        self.earth = wx.StaticBitmap(self,bitmap=self.earth_img, pos=(50,240))
        self.famousplaces = wx.StaticBitmap(self,bitmap=self.famousplaces_img, pos=(400,240))
        self.question_mark = wx.StaticBitmap(self,bitmap=self.question_mark_img, pos=(1100,240))
        self.earth_button = wx.BitmapButton(self, bitmap=self.earthbutton_img, pos=(90,600),style=wx.NO_BORDER)
        self.famousplaces_button = wx.BitmapButton(self, bitmap=self.famousplacesbutton_img, pos=(440,600),style=wx.NO_BORDER)
        self.israel_button = wx.BitmapButton(self, bitmap=self.israelbutton_img, pos=(790,600),style=wx.NO_BORDER)
        self.threequestionsmark = wx.BitmapButton(self, bitmap=self.threequestionsmark_img, pos=(1140,600),style=wx.NO_BORDER)
        self.singleplayer_button_earth = wx.BitmapButton(self,bitmap=self.singleplayer_img, pos=(90,560), style=wx.NO_BORDER)
        self.multiplayer_button_earth = wx.BitmapButton(self,bitmap=self.multiplayer_img, pos=(90,640), style=wx.NO_BORDER)
        self.singleplayer_button_famousplaces = wx.BitmapButton(self,bitmap=self.singleplayer_img, pos=(440,560), style=wx.NO_BORDER)
        self.multiplayer_button_famousplaces = wx.BitmapButton(self,bitmap=self.multiplayer_img, pos=(440,640), style=wx.NO_BORDER)
        self.singleplayer_button_israel = wx.BitmapButton(self,bitmap=self.singleplayer_img, pos=(790,560), style=wx.NO_BORDER)
        self.multiplayer_button_israel = wx.BitmapButton(self,bitmap=self.multiplayer_img, pos=(790,640), style=wx.NO_BORDER)
        self.singleplayer_button_threequestionmarks = wx.BitmapButton(self,bitmap=self.singleplayer_img, pos=(1140,560), style=wx.NO_BORDER)
        self.multiplayer_button_threequestionmarks = wx.BitmapButton(self,bitmap=self.multiplayer_img, pos=(1140,640), style=wx.NO_BORDER)
        self.logo = wx.StaticBitmap(self,bitmap=self.logo_img, pos=(550,-60))
        #self.settings = wx.BitmapButton(self, bitmap=self.settings_img, pos=(20,20))
        self.login_before = wx.BitmapButton(self, bitmap=self.login_img, pos=(320, 20), style=wx.NO_BORDER)
        self.login = wx.BitmapButton(self, bitmap=self.login_img, pos=(320, 20), style=wx.NO_BORDER)
        self.signup_before = wx.BitmapButton(self, bitmap=self.signup_img, pos=(870, 20), style=wx.NO_BORDER)
        self.signup = wx.BitmapButton(self, bitmap=self.signup_img, pos=(870, 20), style=wx.NO_BORDER)
        self.eye_closed_signup = wx.BitmapButton(self, bitmap=self.eye_closed_img, pos=(1110,160),style=wx.NO_BORDER)
        self.eye_open_signup = wx.BitmapButton(self, bitmap=self.eye_open_img, pos=(1110,160),style=wx.NO_BORDER)
        self.eye_closed_login = wx.BitmapButton(self, bitmap=self.eye_closed_img, pos=(250,160),style=wx.NO_BORDER)
        self.eye_open_login = wx.BitmapButton(self, bitmap=self.eye_open_img, pos=(250,160),style=wx.NO_BORDER)

        self.signup_username = wx.TextCtrl(self, value='', pos=(870, 100), size=(220,50))
        self.signup_hide_password = wx.TextCtrl(self, value='', pos=(870, 160), size=(220,50),style=wx.TE_PASSWORD)
        self.signup_show_password = wx.TextCtrl(self, value='', pos=(870, 160), size=(220,50))

        self.login_username = wx.TextCtrl(self, value='', pos=(320, 100), size=(220,50))
        self.login_hide_password = wx.TextCtrl(self, value='', pos=(320, 160), size=(220,50), style=wx.TE_PASSWORD)
        self.login_show_password = wx.TextCtrl(self, value='', pos=(320, 160), size=(220,50))

        font = wx.Font(24,wx.FONTFAMILY_ROMAN,wx.FONTSTYLE_ITALIC,wx.FONTWEIGHT_BOLD)
        password_font = wx.Font(24,wx.FONTFAMILY_ROMAN, wx.FONTSTYLE_ITALIC, wx.FONTWEIGHT_BOLD)
        self.login_username.SetFont(font)
        #self.EnterUsername.SetForegroundColour(wx.Colour(0,0,0))
        #self.EnterUsername.SetBackgroundColour(wx.Colour(135, 206, 235))
        self.login_hide_password.SetFont(password_font)
        self.login_show_password.SetFont(password_font)
        self.show_score.SetFont(font)
        self.show_rounds.SetFont(font)

        self.signup_username.SetFont(font)
        self.signup_hide_password.SetFont(password_font)
        self.signup_show_password.SetFont(password_font)

        self.israel.Hide()
        self.signup.Hide()
        self.login.Hide()
        self.signup_username.Hide()
        self.signup_show_password.Hide()
        self.signup_hide_password.Hide()
        self.login_username.Hide()
        self.login_show_password.Hide()
        self.login_hide_password.Hide()
        self.eye_open_login.Hide()
        self.eye_closed_login.Hide()
        self.eye_open_signup.Hide()
        self.eye_closed_signup.Hide()
        self.store.Hide()
        self.earth.Hide()
        self.famousplaces.Hide()
        self.question_mark.Hide()
        self.earth_button.Hide()
        self.famousplaces_button.Hide()
        self.israel_button.Hide()
        self.threequestionsmark.Hide()
        self.singleplayer_button_earth.Hide()
        self.multiplayer_button_earth.Hide()
        self.singleplayer_button_famousplaces.Hide()
        self.multiplayer_button_famousplaces.Hide()
        self.singleplayer_button_israel.Hide()
        self.multiplayer_button_israel.Hide()
        self.singleplayer_button_threequestionmarks.Hide()
        self.multiplayer_button_threequestionmarks.Hide()
        self.time.Hide()
        self.guess.Hide()
        self.open.Hide()
        self.left.Hide()
        self.up.Hide()
        self.right.Hide()
        self.down.Hide()
        self.fit.Hide()
        self.continue_button.Hide()
        self.endgame.Hide()
        self.show_score.Hide()
        self.show_rounds.Hide()

        self.fit.Bind(wx.EVT_BUTTON, self.fit_to_all_locations)
        self.signup_before.Bind(wx.EVT_BUTTON, self.signup_one)
        self.login_before.Bind(wx.EVT_BUTTON, self.login_one)
        self.eye_closed_signup.Bind(wx.EVT_BUTTON, self.show_pass_signup)
        self.eye_open_signup.Bind(wx.EVT_BUTTON, self.show_pass_signup)
        self.eye_open_login.Bind(wx.EVT_BUTTON, self.show_pass_login)
        self.eye_closed_login.Bind(wx.EVT_BUTTON, self.show_pass_login)
        self.login.Bind(wx.EVT_BUTTON, self.on_login)
        self.signup.Bind(wx.EVT_BUTTON, self.on_signup)
        self.earth_button.Bind(wx.EVT_BUTTON, self.earth_press)
        self.famousplaces_button.Bind(wx.EVT_BUTTON, self.famousplaces_press)
        self.israel_button.Bind(wx.EVT_BUTTON, self.israel_press)
        self.threequestionsmark.Bind(wx.EVT_BUTTON, self.threequestionsmarks_press)
        self.singleplayer_button_earth.Bind(wx.EVT_BUTTON, self.start_game_solo_earth)
        self.left.Bind(wx.EVT_BUTTON, self.move_left)
        self.up.Bind(wx.EVT_BUTTON, self.move_up)
        self.right.Bind(wx.EVT_BUTTON, self.move_right)
        self.down.Bind(wx.EVT_BUTTON, self.move_down)
        self.browser2.Bind(wx.html2.EVT_WEBVIEW_SCRIPT_MESSAGE_RECEIVED, self.get_lat_lon_map)
        self.browser2.AddScriptMessageHandler('message')
        self.open.Bind(wx.EVT_BUTTON, self.open_map)
        self.guess.Bind(wx.EVT_BUTTON, self.send_guess)
        self.continue_button.Bind(wx.EVT_BUTTON, self.on_continue)
        self.singleplayer_button_israel.Bind(wx.EVT_BUTTON, self.start_game_solo_israel)
        self.singleplayer_button_famousplaces.Bind(wx.EVT_BUTTON, self.start_game_solo_famousplaces)

    def signup_one(self, event):
        self.signup_before.Hide()
        self.signup.Show()
        self.signup_hide_password.Show()
        self.signup_username.Show()
        self.eye_closed_signup.Show()
        self.is_closed_signup = True
        if self.login.IsShown():
            self.login.Hide()
            self.login_before.Show()
            self.login_username.SetValue('')
            self.login_username.Hide()
            if self.is_closed_login:
                self.login_hide_password.Hide()
                self.login_hide_password.SetValue('')
                self.eye_closed_login.Hide()
            else:
                self.login_show_password.Hide()
                self.login_show_password.SetValue('')
                self.eye_open_login.Hide()

    def login_one(self, event):
        self.login_before.Hide()
        self.login.Show()
        self.login_hide_password.Show()
        self.login_username.Show()
        self.eye_closed_login.Show()
        self.is_closed_login = True
        if self.signup.IsShown():
            self.signup.Hide()
            self.signup_before.Show()
            self.signup_username.SetValue('')
            self.signup_username.Hide()
            if self.is_closed_signup:
                self.signup_hide_password.Hide()
                self.signup_hide_password.SetValue('')
                self.eye_closed_signup.Hide()
            else:
                self.signup_show_password.Hide()
                self.signup_show_password.SetValue('')
                self.eye_open_signup.Hide()

    def show_pass_signup(self, event):
        if self.signup_hide_password.IsShown():
            current_value = self.signup_hide_password.GetValue()
            self.signup_hide_password.SetValue('')
            self.signup_hide_password.Hide()
            self.signup_show_password.Show()
            self.signup_show_password.SetValue(current_value)
            self.eye_closed_signup.Hide()
            self.eye_open_signup.Show()
            self.is_closed_signup = False
        else:
            current_value = self.signup_show_password.GetValue()
            self.signup_show_password.Hide()
            self.signup_show_password.SetValue('')
            self.signup_hide_password.Show()
            self.signup_hide_password.SetValue(current_value)
            self.eye_closed_signup.Show()
            self.eye_open_signup.Hide()
            self.is_closed_signup = True

    def show_pass_login(self, event):
        if self.login_hide_password.IsShown():
            current_value = self.login_hide_password.GetValue()
            self.login_hide_password.SetValue('')
            self.login_hide_password.Hide()
            self.login_show_password.Show()
            self.login_show_password.SetValue(current_value)
            self.eye_closed_login.Hide()
            self.eye_open_login.Show()
            self.is_closed_login = False
        else:
            current_value = self.login_show_password.GetValue()
            self.login_show_password.Hide()
            self.login_show_password.SetValue('')
            self.login_hide_password.Show()
            self.login_hide_password.SetValue(current_value)
            self.eye_closed_login.Show()
            self.eye_open_login.Hide()
            self.is_closed_login = True

    def sound(self, event):
        if self.Sound_Enabled:
            self.showsound.SetBitmap(self.Sound_off)
            self.Sound_Enabled = False
            pygame.mixer.music.stop()
        else:
            self.showsound.SetBitmap(self.sound_on)
            self.Sound_Enabled = True
            pygame.mixer.music.load('Sneaky Snitch (Kevin MacLeod) - Gaming Background Music (HD).mp3')
            pygame.mixer.music.play(-1)

        self.showsound.Refresh()


    def show_users(self):
        self.display_users.Clear()
        for n in self.all_users:
            self.display_users.Append(n)

    def find_user(self, evt):
        self.to_user = self.display_users.GetString(self.display_users.GetSelection())

        if self.to_user != 'PUBLIC':
            self.msg.Append("Got user to send to " + self.to_user)
        else:
            self.msg.Append("will send a public message if send button is pressed")

    def earth_press(self, event):
        self.earth_button.Hide()
        self.singleplayer_button_earth.Show()
        self.multiplayer_button_earth.Show()
        if not self.famousplaces_button.IsShown():
            self.singleplayer_button_famousplaces.Hide()
            self.multiplayer_button_famousplaces.Hide()
            self.famousplaces_button.Show()
        elif not self.israel_button.IsShown():
            self.singleplayer_button_israel.Hide()
            self.multiplayer_button_israel.Hide()
            self.israel_button.Show()
        elif not self.threequestionsmark.IsShown():
            self.singleplayer_button_threequestionmarks.Hide()
            self.multiplayer_button_threequestionmarks.Hide()
            self.threequestionsmark.Show()

    def famousplaces_press(self, event):
        self.famousplaces_button.Hide()
        self.singleplayer_button_famousplaces.Show()
        self.multiplayer_button_famousplaces.Show()
        if not self.earth_button.IsShown():
            self.singleplayer_button_earth.Hide()
            self.multiplayer_button_earth.Hide()
            self.earth_button.Show()
        elif not self.israel_button.IsShown():
            self.singleplayer_button_israel.Hide()
            self.multiplayer_button_israel.Hide()
            self.israel_button.Show()
        elif not self.threequestionsmark.IsShown():
            self.singleplayer_button_threequestionmarks.Hide()
            self.multiplayer_button_threequestionmarks.Hide()
            self.threequestionsmark.Show()

    def israel_press(self, event):
        self.israel_button.Hide()
        self.singleplayer_button_israel.Show()
        self.multiplayer_button_israel.Show()
        if not self.earth_button.IsShown():
            self.singleplayer_button_earth.Hide()
            self.multiplayer_button_earth.Hide()
            self.earth_button.Show()
        elif not self.famousplaces_button.IsShown():
            self.singleplayer_button_famousplaces.Hide()
            self.multiplayer_button_famousplaces.Hide()
            self.famousplaces_button.Show()
        elif not self.threequestionsmark.IsShown():
            self.singleplayer_button_threequestionmarks.Hide()
            self.multiplayer_button_threequestionmarks.Hide()
            self.threequestionsmark.Show()

    def threequestionsmarks_press(self, event):
        self.threequestionsmark.Hide()
        self.singleplayer_button_threequestionmarks.Show()
        self.multiplayer_button_threequestionmarks.Show()
        if not self.earth_button.IsShown():
            self.singleplayer_button_earth.Hide()
            self.multiplayer_button_earth.Hide()
            self.earth_button.Show()
        elif not self.famousplaces_button.IsShown():
            self.singleplayer_button_famousplaces.Hide()
            self.multiplayer_button_famousplaces.Hide()
            self.famousplaces_button.Show()
        elif not self.israel_button.IsShown():
            self.singleplayer_button_israel.Hide()
            self.multiplayer_button_israel.Hide()
            self.israel_button.Show()

    def start_game_solo_earth(self, event):
        send_with_AES(self.client_sock, 'STARSE|'.encode('utf-8'), self.DiffieHellmankey, self.IV)
        self.mode = 'solo'
        self.version = 'earth'
        self.rounds = 5

    def start_game_solo_famousplaces(self, event):
        send_with_AES(self.client_sock, 'STARSF|'.encode('utf-8'), self.DiffieHellmankey, self.IV)
        print('ppp')
        self.mode = 'solo'
        self.version = 'famousplaces'
        self.rounds = 5

    def start_game_solo_israel(self, event):
        send_with_AES(self.client_sock, 'STARSI|'.encode('utf-8'), self.DiffieHellmankey, self.IV)
        self.mode = 'solo'
        self.version = 'israel'
        self.rounds = 5

    def start_game_solo_question_marks(self, event):
        send_with_AES(self.client_sock, 'STARSQ|'.encode('utf-8'), self.DiffieHellmankey, self.IV)
        self.mode = 'solo'
        self.version = 'question_marks'
        self.rounds = 5

    def show_hide_after_login(self):
        self.login.Hide()
        self.login_before.Hide()
        self.login_username.Hide()
        self.login_hide_password.Hide()
        self.login_show_password.Hide()
        self.eye_open_login.Hide()
        self.eye_closed_login.Hide()
        self.signup.Hide()
        self.signup_before.Hide()
        self.signup_username.Hide()
        self.signup_hide_password.Hide()
        self.signup_show_password.Hide()
        self.eye_open_signup.Hide()
        self.eye_closed_signup.Hide()

        self.store.Show()
        self.israel.Show()
        self.earth.Show()
        self.question_mark.Show()
        self.famousplaces.Show()
        self.earth_button.Show()
        self.famousplaces_button.Show()
        self.israel_button.Show()
        self.threequestionsmark.Show()

    def onExit(self, event):
        self.Destroy()

    def CloseConnection(self, event):
        if self.state != 'start':
            send_with_AES(self.client_sock, 'DISCON|', self.DiffieHellmankey, self.IV)
            self.client_sock.close()
            # self.listener.join()
            self.msg.Append("Connection Closed")
        print("Bye 2")

        self.Destroy()

    def on_endgame(self):
        self.fit.Hide()
        self.continue_button.Hide()
        self.sizer.Hide(2)
        self.show_rounds.Hide()
        self.show_score.Hide()
        self.logo.Show()
        self.earth.Show()
        self.famousplaces.Show()
        self.israel.Show()
        self.threequestionsmark.Show()
        self.earth_button.Show()
        self.famousplaces_button.Show()
        self.israel_button.Show()
        self.question_mark.Show()

    def on_continue(self, event):
        self.clear_results()
        if self.mode == 'solo':
            if self.rounds == 0:
                dlg = wx.MessageDialog(self,f"You got {self.real_score} points", caption="Points", style=wx.OK)
                dlg.ShowModal()
                dlg.Destroy()
                self.on_endgame()
                return
            self.sizer.Hide(2)
            self.rounds -= 1
            self.show_score.SetLabel(f'Your score is: {self.real_score}!')
            self.show_rounds.SetLabel(f'Rounds left: {self.rounds}!')
            self.show_rounds.Hide()
            self.show_rounds.Show()
            self.fit.Hide()
            self.continue_button.Hide()
            self.send_by_version()
        else:
            pass

    def send_by_version(self):
        if self.version == 'earth':
            send_with_AES(self.client_sock, 'STARSE|'.encode('utf-8'), self.DiffieHellmankey, self.IV)
        elif self.version == 'famousplaces':
            send_with_AES(self.client_sock, 'STARSF|'.encode('utf-8'), self.DiffieHellmankey, self.IV)
        elif self.version == 'israel':
            send_with_AES(self.client_sock, 'STARSI|'.encode('utf-8'), self.DiffieHellmankey, self.IV)
        else:
            send_with_AES(self.client_sock, 'STARSQ|'.encode('utf-8'), self.DiffieHellmankey, self.IV)

    def hide_for_game(self):
        self.logo.Hide()
        self.store.Hide()
        self.singleplayer_button_earth.Hide()
        self.singleplayer_button_israel.Hide()
        self.singleplayer_button_famousplaces.Hide()
        self.singleplayer_button_threequestionmarks.Hide()
        self.earth.Hide()
        self.famousplaces.Hide()
        self.israel.Hide()
        self.question_mark.Hide()
        self.multiplayer_button_earth.Hide()
        self.multiplayer_button_israel.Hide()
        self.multiplayer_button_famousplaces.Hide()
        self.multiplayer_button_threequestionmarks.Hide()
        self.earth_button.Hide()
        self.famousplaces_button.Hide()
        self.threequestionsmark.Hide()
        self.israel_button.Hide()
        self.browser.LoadURL('about:blank')

    def on_signup(self, event):
        if self.is_closed_signup:
            if self.signup_username.Value == "" or self.signup_hide_password.Value == "":
                dlg = wx.MessageDialog(self,"Please enter username and password", caption="Error", style=wx.OK | wx.ICON_ERROR)
                dlg.ShowModal()
                dlg.Destroy()
                return
        else:
            if self.signup_username.Value == "" or self.signup_show_password.Value == "":
                dlg = wx.MessageDialog(self,"Please enter username and password", caption="Error", style=wx.OK | wx.ICON_ERROR)
                dlg.ShowModal()
                dlg.Destroy()
                return
        try:
            self.client_sock = socket.socket()
            self.client_sock.connect((self.ip, 33445))
            self.listener = threading.Thread(target=self.listen)
            if not self.GeneratedDH:
                self.DiffieHellman(self.client_sock)
            if self.is_closed_signup:
                send_with_AES(self.client_sock,
                                    "SIGNUP|" + self.signup_username.Value + "|" + self.signup_hide_password.Value,
                                    self.DiffieHellmankey, self.IV)
            else:
                send_with_AES(self.client_sock,
                                    "SIGNUP|" + self.signup_username.Value + "|" + self.signup_show_password.Value,
                                    self.DiffieHellmankey, self.IV)
            self.state = "signup_sent"
            self.listener.start()
        except Exception as err:
            dlg = wx.MessageDialog(self, "Error while try to connect msg=" + str(err), caption="Error", style=wx.OK | wx.ICON_ERROR)
            dlg.ShowModal()
            dlg.Destroy()


    def on_login(self, event):
        if self.is_closed_login:
            if self.login_username.Value == "" or self.login_hide_password.Value == "":
                dlg = wx.MessageDialog(self,"Please enter username and password", caption="Error", style=wx.OK | wx.ICON_ERROR)
                dlg.ShowModal()
                dlg.Destroy()
                return
        else:
            if self.login_username.Value == "" or self.login_show_password.Value == "":
                dlg = wx.MessageDialog(self, "Please enter username and password", caption="Error",style=wx.OK | wx.ICON_ERROR)
                dlg.ShowModal()
                dlg.Destroy()
                return
        try:
            self.client_sock = socket.socket()
            self.client_sock.connect((self.ip, 33445))
            self.listener = threading.Thread(target=self.listen)
            if not self.GeneratedDH:
                self.DiffieHellman(self.client_sock)
            if self.is_closed_login:
                send_with_AES(self.client_sock,
                                    "LOGIN_|" + self.login_username.Value + "|" + self.login_hide_password.Value,
                                    self.DiffieHellmankey, self.IV)
            else:
                send_with_AES(self.client_sock,
                                    "LOGIN_|" + self.login_username.Value + "|" + self.login_show_password.Value,
                                    self.DiffieHellmankey, self.IV)
            self.state = "login_sent"
            self.listener.start()
        except Exception as err:
            dlg = wx.MessageDialog(self, "Error while try to connect msg=" + str(err), caption="Error", style=wx.OK | wx.ICON_ERROR)
            dlg.ShowModal()
            dlg.Destroy()

    def listen(self):
        while True:
            try:
                self.client_sock.settimeout(1)
                data = recv_with_AES(self.client_sock, self.DiffieHellmankey, self.IV).decode('utf-8')
                if data == "":
                    dlg = wx.MessageDialog(self, "Error, Lost connection with server", caption="Error",
                                           style=wx.OK | wx.ICON_ERROR)
                    dlg.ShowModal()
                    dlg.Destroy()
                    break
                    #remeber to send to server that user left
                action = data[:6]
                data = data[7:]
                fields = data.split('|')
                if action == "LOGINR":
                    if fields[0] == "Ok":
                        self.state = "user_connected"
                        self.username = self.login_username.Value
                        self.show_hide_after_login()
                        #self.SetTitle(self.username + " Connected ")
                        dlg = wx.MessageDialog(self, "You've connected successfully and you're now online", caption="Successful connection",
                                               style=wx.OK)
                        dlg.ShowModal()
                        dlg.Destroy()
                    elif fields[0] == 'ARC':
                        dlg = wx.MessageDialog(self, "User already connected", caption="Error",
                                               style=wx.OK | wx.ICON_ERROR)
                        dlg.ShowModal()
                        dlg.Destroy()
                        self.GeneratedDH = False
                        return
                    else:
                        dlg = wx.MessageDialog(self, "Error Wrong user or password. Try again", caption="Error",
                                               style=wx.OK | wx.ICON_ERROR)
                        dlg.ShowModal()
                        dlg.Destroy()
                        self.GeneratedDH = False
                        return
                elif action == "SIGNOK":
                    dlg = wx.MessageDialog(self, "you're signed up", caption="Successful signup",
                                           style=wx.OK)
                    dlg.ShowModal()
                    dlg.Destroy()
                    self.signup.Hide()
                    self.signup_before.Show()
                    self.signup_username.Hide()
                    self.signup_username.SetValue('')
                    if self.is_closed_signup:
                        self.signup_hide_password.SetValue('')
                        self.eye_closed_signup.Hide()
                        self.signup_hide_password.Hide()
                    else:
                        self.signup_show_password.SetValue('')
                        self.eye_open_signup.Hide()
                        self.signup_show_password.Hide()
                    self.GeneratedDH = False
                    return
                elif action == 'SIGNNO':
                    dlg = wx.MessageDialog(self, "Username already taken, pick another one", caption="Error",
                                           style=wx.OK | wx.ICON_ERROR)
                    dlg.ShowModal()
                    dlg.Destroy()
                    self.GeneratedDH = False
                    return
                elif action == 'LATLON':
                    print(fields[0])
                    print(fields[1])
                    self.actual_location = (float(fields[0]),float(fields[1]))
                    self.lat = float(fields[0])
                    self.lon = float(fields[1])
                    wx.CallAfter(self.hide_for_game)
                    wx.CallAfter(self.reopen_streetview)
                    wx.CallAfter(self.sizer.Layout)
                    self.time.Show()
                    self.open.Show()
                    self.left.Show()
                    self.up.Show()
                    self.right.Show()
                    self.down.Show()
                    self.show_score.Show()
                    self.show_rounds.Show()
                elif action == 'SCORES':
                    self.score = fields[0]
                    if 5000 - int(float(self.score)) < 0:
                        self.real_score += 0
                    else:
                        self.real_score += 5000 - int(float(self.score))
                    self.time.Hide()
                    self.sizer.Hide(1)
                    self.guess.Hide()
                    self.fit.Show()
                    self.continue_button.Show()
                    wx.CallAfter(self.create_map_html)
                    wx.CallAfter(self.set_round_results, [{'name': self.username, 'lat': float(self.user_lat), 'lon': float(self.user_lon),'distance': float(self.score)}],[],float(self.lat), float(self.lon))
                elif action == 'SCOREM':
                    self.score = fields[0]
                    self.time.Hide()
                    self.sizer.Hide(1)
                    self.guess.Hide()
                    self.fit.Show()
                    self.create_map_html()
                    self.set_round_results(
                        [{'name': self.username, 'lat': self.user_lat, 'lon': self.user_lon,
                          'distance': float(self.score)}],
                        [],
                        self.lat, self.lon
                    )
                elif action == 'ERRORR':
                    dlg = wx.MessageDialog(self, fields[0], caption="Error",
                                           style=wx.OK | wx.ICON_ERROR)
                    dlg.ShowModal()
                    dlg.Destroy()
                else:
                    dlg = wx.MessageDialog(self, "Got unknown message", caption="Error",
                                           style=wx.OK | wx.ICON_ERROR)
                    dlg.ShowModal()
                    dlg.Destroy()
            except socket.error as e:
                if e.errno == 10035 or str(e) == "timed out":
                    continue
                dlg = wx.MessageDialog(self, "Listener exit sock exception", caption="Error",
                                       style=wx.OK | wx.ICON_ERROR)
                dlg.ShowModal()
                dlg.Destroy()
                break
            except BaseException as e:
                dlg = wx.MessageDialog(self, f"Listener exit {e}", caption="Error",
                                       style=wx.OK | wx.ICON_ERROR)
                dlg.ShowModal()
                dlg.Destroy()
                break

    def open_map(self, event):
        self.sizer.Hide(0)
        self.left.Hide()
        self.up.Hide()
        self.right.Hide()
        self.down.Hide()
        self.open.Hide()
        self.guess.Show()
        self.browser2.LoadURL(self.MapPath)
        self.sizer.Show(1)
        self.sizer.Layout()  # Recalculate layout
        self.browser2.Show()  # Make sure WebView is shown
        self.browser2.Refresh()

    def send_guess(self, event):
        if not self.user_lat:
            dlg = wx.MessageDialog(self, f"You need to guess first", caption="Error",
                                   style=wx.OK | wx.ICON_ERROR)
            dlg.ShowModal()
            dlg.Destroy()
            return
        send_with_AES(self.client_sock, f'GUESS_|{self.user_lat}|{self.user_lon}', self.DiffieHellmankey, self.IV)

    def get_lat_lon_map(self, event):
        try:
            msg = event.GetString()
            data = json.loads(msg)
            self.user_lat = data.get("lat")
            self.user_lon = data.get("lon")
        except Exception as e:
            print("Error decoding message:", e)

    def create_map_html(self):
        print("[create_map_html] writing HTML to temp file")
        html_content = """
        <!DOCTYPE html>
        <html>
        <head>
            <title>GeoGuesser Results Map</title>
            <meta charset="utf-8" />
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" />
            <style>
                body { 
                    margin: 0; 
                    padding: 0; 
                    font-family: Arial, sans-serif;
                }
                #map { 
                    height: 100vh; 
                    width: 100%;
                }
                .distance-label {
                    background: rgba(255, 255, 255, 0.9);
                    border: 1px solid #ccc;
                    border-radius: 3px;
                    padding: 2px 6px;
                    font-size: 12px;
                    font-weight: bold;
                    color: #333;
                }
                .custom-pin {
                    width: 30px;
                    height: 30px;
                    border-radius: 50% 50% 50% 0;
                    transform: rotate(-45deg);
                    border: 2px solid white;
                    box-shadow: 0 2px 4px rgba(0,0,0,0.3);
                }
                .pin-green { background-color: #22c55e; }
                .pin-red { background-color: #ef4444; }
                .flag-icon {
                    width: 30px;
                    height: 20px;
                    background-color: #ffd700;
                    border: 2px solid white;
                    box-shadow: 0 2px 4px rgba(0,0,0,0.3);
                    position: relative;
                }
                .flag-icon::before {
                    content: '🏁';
                    position: absolute;
                    top: -5px;
                    left: 2px;
                    font-size: 16px;
                }
            </style>
        </head>
        <body>
            <div id="map"></div>
            <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
            <script>
                console.log('Starting map initialization...');

                // Initialize the map immediately
                var map = L.map('map').setView([20, 0], 2);
                var markers = [];
                var lines = [];

                // Add OpenStreetMap tiles
                L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
                    attribution: '© OpenStreetMap contributors',
                    maxZoom: 18
                }).addTo(map);

                // Custom pin icons
                var greenPinIcon = L.divIcon({
                    className: 'custom-pin pin-green',
                    iconSize: [30, 30],
                    iconAnchor: [15, 30],
                    popupAnchor: [0, -30]
                });

                var redPinIcon = L.divIcon({
                    className: 'custom-pin pin-red',
                    iconSize: [30, 30],
                    iconAnchor: [15, 30],
                    popupAnchor: [0, -30]
                });

                var flagIcon = L.divIcon({
                    className: 'flag-icon',
                    iconSize: [30, 20],
                    iconAnchor: [15, 20],
                    popupAnchor: [0, -20],
                    html: '<div style="background: linear-gradient(45deg, #ffd700, #ffed4e); width: 100%; height: 100%; position: relative;"><span style="position: absolute; top: -2px; left: 4px; font-size: 14px;">🏁</span></div>'
                });

                function clearMap() {
                    console.log('Clearing map...');
                    markers.forEach(marker => map.removeLayer(marker));
                    lines.forEach(line => map.removeLayer(line));
                    markers = [];
                    lines = [];
                }

                function addDistanceLine(lat1, lon1, lat2, lon2, distance, color, playerName) {
                    var line = L.polyline([[lat1, lon1], [lat2, lon2]], {
                        color: color,
                        weight: 3,
                        opacity: 0.8,
                        dashArray: '10, 10'
                    }).addTo(map);
                    lines.push(line);

                    var midLat = (lat1 + lat2) / 2;
                    var midLon = (lon1 + lon2) / 2;

                    var distanceMarker = L.marker([midLat, midLon], {
                        icon: L.divIcon({
                            className: 'distance-label',
                            html: playerName + ': ' + parseFloat(distance).toFixed(0) + ' km',
                            iconSize: [120, 20],
                            iconAnchor: [60, 10]
                        })
                    }).addTo(map);
                    markers.push(distanceMarker);
                }

                function setMultiPlayerResults(team1Players, team2Players, actualLat, actualLon) {
                    console.log('Setting multiplayer results...', team1Players, team2Players);
                    clearMap();

                    // Add actual location (flag)
                    var actualMarker = L.marker([actualLat, actualLon], {icon: flagIcon})
                        .bindPopup('<b>Actual Location</b>')
                        .addTo(map);
                    markers.push(actualMarker);

                    // Add team 1 players (green pins)
                    if (team1Players && team1Players.length > 0) {
                        team1Players.forEach(function(player) {
                            var playerMarker = L.marker([player.lat, player.lon], {icon: greenPinIcon})
                                .bindPopup('<b>' + player.name + '</b><br>Distance: ' + parseFloat(player.distance).toFixed(1) + ' km')
                                .addTo(map);
                            markers.push(playerMarker);
                            addDistanceLine(actualLat, actualLon, player.lat, player.lon, player.distance, '#22c55e', player.name);
                        });
                    }

                    // Add team 2 players (red pins)
                    if (team2Players && team2Players.length > 0) {
                        team2Players.forEach(function(player) {
                            var playerMarker = L.marker([player.lat, player.lon], {icon: redPinIcon})
                                .bindPopup('<b>' + player.name + '</b><br>Distance: ' + parseFloat(player.distance).toFixed(1) + ' km')
                                .addTo(map);
                            markers.push(playerMarker);
                            addDistanceLine(actualLat, actualLon, player.lat, player.lon, player.distance, '#ef4444', player.name);
                        });
                    }

                    fitToLocations();
                }

                function fitToLocations() {
                    console.log('Fitting to locations...');
                    var group = new L.featureGroup(markers.filter(m => m.getLatLng));
                    if (group.getLayers().length > 0) {
                        map.fitBounds(group.getBounds().pad(0.1));
                    }
                }

                function clearResults() {
                    clearMap();
                    map.setView([20, 0], 2);
                }

                // Make functions available to Python
                window.setMultiPlayerResults = setMultiPlayerResults;
                window.fitToLocations = fitToLocations;
                window.clearResults = clearResults;

                console.log('Map initialized successfully');
            </script>
        </body>
        </html>
            """

        # Use SetPage instead of file loading - this is more reliable
        try:
            print("[create_map_html] Using SetPage method")
            self.webview.SetPage(html_content, "")
            self.webview.Show()
            self.sizer.Show(2)
            self.sizer.Layout()
            print("[create_map_html] SetPage completed")
        except Exception as e:
            print(f"[create_map_html] SetPage failed: {e}")
            # Fallback to file method if SetPage fails
            with tempfile.NamedTemporaryFile(delete=False, suffix=".html", mode="w", encoding="utf-8") as f:
                f.write(html_content)
                local_file_path = pathlib.Path(f.name).resolve()

            file_url = "file:///" + str(local_file_path).replace("\\", "/")
            print(f"[create_map_html] Fallback to file: {file_url}")
            self.webview.LoadURL(file_url)

    def reopen_streetview(self):
        html_content = f"""
        <!DOCTYPE html>
        <html>
          <head>
            <meta charset="utf-8">
            <title>Street View</title>
            <style>
              html, body {{
                margin: 0;
                padding: 0;
                height: 100%;
                width: 100%;
              }}
              iframe {{
                border: none;
                height: 100%;
                width: 100%;
              }}
            </style>
          </head>
          <body>
            <iframe
              src="https://www.google.com/maps?q=&layer=c&cbll={self.lat},{self.lon}&cbp=11,0,0,0,0&output=svembed"
              allowfullscreen
              loading="lazy"
              referrerpolicy="no-referrer-when-downgrade">
            </iframe>
          </body>
        </html>
        """

        # Instead of loading from file, set HTML directly
        try:
            self.browser.SetPage(html_content, "")
            self.browser.Show()
            self.browser.Refresh()
        except Exception as e:
            # Fallback to file method
            path = pathlib.Path(self.streetviewpath).resolve()
            with open(path, 'w', encoding='utf-8') as f:
                f.write(html_content)

            file_url = 'file:///' + str(path).replace("\\", "/") if os.name == 'nt' else 'file://' + str(path)
            self.browser.LoadURL(file_url)
            self.sizer.Show(0)
            self.sizer.Layout()  # Recalculate layout
            self.browser.Show()  # Make sure WebView is shown
            self.browser.Refresh()

    def move_left(self, event):
        self.lat -= 0.0005
        if not self.check_valid():
            dlg = wx.MessageDialog(self, f"Reached max left movement, can't move anymore left", caption="Error",
                                   style=wx.OK | wx.ICON_ERROR)
            dlg.ShowModal()
            dlg.Destroy()
            self.lat += 0.0005
            return
        self.reopen_streetview()

    def move_right(self, event):
        self.lat += 0.0005
        if not self.check_valid():
            dlg = wx.MessageDialog(self, f"Reached max right movement, can't move anymore right", caption="Error",
                                   style=wx.OK | wx.ICON_ERROR)
            dlg.ShowModal()
            dlg.Destroy()
            self.lat -= 0.0005
            return
        self.reopen_streetview()

    def move_up(self, event):
        self.lon += 0.0005
        if not self.check_valid():
            dlg = wx.MessageDialog(self, f"Reached max up movement, can't move anymore up", caption="Error",
                                   style=wx.OK | wx.ICON_ERROR)
            dlg.ShowModal()
            dlg.Destroy()
            self.lon -= 0.0005
            return
        self.reopen_streetview()

    def move_down(self, event):
        self.lon -= 0.0005
        if not self.check_valid():
            dlg = wx.MessageDialog(self, f"Reached max down movement, can't move anymore down", caption="Error",
                                   style=wx.OK | wx.ICON_ERROR)
            dlg.ShowModal()
            dlg.Destroy()
            self.lon += 0.0005
            return
        self.reopen_streetview()

    def check_valid(self):
        url = (
            f"https://maps.googleapis.com/maps/api/streetview/metadata?"
            f"location={self.lat},{self.lon}&key={self.api_key}"
        )
        response = requests.get(url)
        if response.status_code != 200:
            return False
        data = response.json()
        if data['status'] != 'OK':
            return False
        return True

    def set_round_results(self, team1_players, team2_players, actual_lat, actual_lon):
        if not self.webview:
            return
        self.team1_guesses = team1_players
        self.team2_guesses = team2_players
        self.actual_location = (actual_lat, actual_lon)

    def on_map_loaded(self, event):
        """Called when the map finishes loading - this updates the map with data"""
        print("[on_map_loaded] Map loaded, updating with results...")

        def update_map():
            try:
                if hasattr(self, 'actual_location') and self.actual_location:
                    actual_lat, actual_lon = self.actual_location
                    team1_json = json.dumps(self.team1_guesses)
                    team2_json = json.dumps(self.team2_guesses)

                    print(f"[on_map_loaded] Updating map: {team1_json}, {team2_json}")

                    script = f"setMultiPlayerResults({team1_json}, {team2_json}, {actual_lat}, {actual_lon});"
                    self.webview.RunScript(script)
                    print("[on_map_loaded] Map updated successfully")
                else:
                    print("[on_map_loaded] No location data available yet")
            except Exception as e:
                print(f"[on_map_loaded] Error updating map: {e}")

        # Give the browser time to fully parse the JavaScript
        wx.CallLater(1000, update_map)

    def clear_results(self):
        if not self.webview:
            return
        self.team1_guesses = []
        self.team2_guesses = []
        self.actual_location = None
        self.webview.RunScript("clearResults();")

    def fit_to_all_locations(self, event):
        """Fit map to show all markers"""
        print("[fit_to_all_locations] Fitting map view")

        if not self.webview:
            wx.MessageDialog(self, "Map not loaded yet", "Error", wx.OK | wx.ICON_ERROR).ShowModal()
            return

        try:
            self.webview.RunScript("fitToLocations();")
            print("[fit_to_all_locations] Fit command sent")
        except Exception as e:
            print(f"[fit_to_all_locations] Error: {e}")
            wx.MessageDialog(self, f"Error fitting map: {e}", "Error", wx.OK | wx.ICON_ERROR).ShowModal()


    def DiffieHellman(self, s: socket.socket):
        data = recv_by_size(s).decode('utf-8')
        splited_data = data.split('|')
        p = int(splited_data[1])
        g = int(splited_data[2])
        a = secrets.randbelow(p - 2) + 1
        A = pow(g, a, p)
        send_with_size(s, f'DIFHEL|{str(A)}')
        data = recv_by_size(s).decode('utf-8')
        splited_data = data.split('|')
        B = int(splited_data[1])
        key = pow(B, a, p)
        shared_secret_bytes = key.to_bytes((key.bit_length() + 7) // 8, 'big')

        self.GeneratedDH = True
        self.DiffieHellmankey = hashlib.sha256(shared_secret_bytes).digest()


class EndGamePanel(wx.Panel):
    pass



class MainFrame(wx.Frame):
    def __init__(self, name, ip):
        super().__init__(None, title=name, size=(WIDTH,HEIGHT))
        panel = LobbyPanel(self,ip)
        #panel.SetBackgroundColour(wx.Colour(128,0,32))




def main():
    if len(argv) < 2:
        print ("Command line: Missing  IP ")
        exit()
    else:
        ip = argv[1]


    app = wx.App(0)
    frame = MainFrame('WX Chat Client', ip)
    frame.Show()
    app.MainLoop()



if __name__ == '__main__':
    main()