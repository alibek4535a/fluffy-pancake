from pygame.locals import *
import os,sys,pygame,random

class Мотивация_кот():
    def __init__(self):
        self.программ_работает = True
        self.clock = pygame.time.Clock()
        self.delta = self.clock.tick(0) / 1000
        
        
        картинка_кот_стоит = image('\картинка\кот_стоит.png')
        размер = 0.8
        картинка_кот_стоит = pygame.transform.scale(картинка_кот_стоит,(картинка_кот_стоит.get_width() * размер,картинка_кот_стоит.get_height() * размер))



        картинка_кот_стоит1 = image('\картинка\кот_стоит1.png')
        размер = 0.4
        картинка_кот_стоит1 = pygame.transform.scale(картинка_кот_стоит1,(картинка_кот_стоит1.get_width() * размер,картинка_кот_стоит1.get_height() * размер))
        
        мурчает_кот = Sound('\звук\мурчает_кот.wav')
        
        self.картинка_прикол = {
            'стоит кот':картинка_кот_стоит,
            'стоит кот1':картинка_кот_стоит1,
        }
        
        self.звук_мурчает = {
            'тип':мурчает_кот,
            'работает':True,
            'таймер':0,
        }
        
        self.мотивация_звук = {
            'детский голос как женщий потом мужской иди работает':Sound('\звук\голос_прикол.wav'),
            'работает1':True,
            'таймер1':0,
        }
        
        self.кот1_позиция_x = screen.get_rect().centerx - 300 - self.картинка_прикол['стоит кот'].get_width()
        
        self.кот1_позиция_y = screen.get_rect().bottom - self.картинка_прикол['стоит кот'].get_height() + 30
        
        self.позиция_обратно = True
        
        рук_картинка = image('\картинка\рук_глади.png')
        
        размер = 0.3
        рук_картинка = pygame.transform.scale(рук_картинка,(рук_картинка.get_width() * размер,рук_картинка.get_height() * размер))
        
        self.рук = {
            'картинка':рук_картинка,
            'работает':True,
        }
        
        self.мышь = pygame.mouse.get_pos()
        
    def устройства(self):
        for i in pygame.event.get():
            if i.type == KEYDOWN:
                if i.key == K_ESCAPE:
                    self.программ_работает = False
                
                if i.type == QUIT:
                    self.программ_работает = False
        
        self.мышь = pygame.mouse.get_pos()
    
    def работает(self):
        self.устройства()
        
        x = screen.get_rect().centerx + 300
        y =  screen.get_rect().bottom - self.картинка_прикол['стоит кот1'].get_height() + 30
        
        if not self.звук_мурчает['работает']:
            x += random.randint(-3,3)
            y += random.randint(-3,3)
            
        screen.blit(self.картинка_прикол['стоит кот1'],(x,y))
        
        стоит_кот1 = self.картинка_прикол['стоит кот1'].get_rect()
        стоит_кот1.x = screen.get_rect().centerx + 300 
        стоит_кот1.y = screen.get_rect().bottom - self.картинка_прикол['стоит кот1'].get_height() + 30
        
        if стоит_кот1.collidepoint((self.мышь)):
            мышь_скорость = pygame.mouse.get_rel()
            мышь_скорость = (мышь_скорость[0] * 0.1,мышь_скорость[1] * 0.1)
            
            if мышь_скорость[0] != 0 or мышь_скорость[0] != 0 or мышь_скорость[1] != 0 or мышь_скорость[1] != 0:
                if self.звук_мурчает['работает']:
                    self.звук_мурчает['работает'] = False
                    self.звук_мурчает['тип'].play(-1)
                self.звук_мурчает['таймер'] = pygame.time.get_ticks() + 100
            else:
                if not self.звук_мурчает['работает'] and self.звук_мурчает['таймер'] < pygame.time.get_ticks():
                    self.звук_мурчает['работает'] = True
                    self.звук_мурчает['тип'].stop()
            
            if self.рук['работает']:
                pygame.mouse.set_visible(False)
                self.рук['работает'] = False
            screen.blit(self.рук['картинка'],(self.мышь[0] - self.рук['картинка'].get_width()//2,self.мышь[1]))
        else:
            if not self.рук['работает']:
                self.рук['работает'] = True
                pygame.mouse.set_visible(True)
            if not self.звук_мурчает['работает'] and self.звук_мурчает['таймер'] < pygame.time.get_ticks():
                self.звук_мурчает['работает'] = True
                self.звук_мурчает['тип'].stop()
        
        screen.blit(self.картинка_прикол['стоит кот'],(self.кот1_позиция_x,self.кот1_позиция_y))
        
        rect = self.картинка_прикол['стоит кот'].get_rect()
        rect.x = screen.get_rect().centerx - 300 - self.картинка_прикол['стоит кот'].get_width()
        rect.y =  screen.get_rect().bottom - self.картинка_прикол['стоит кот'].get_height() + 30
        
        if rect.collidepoint(self.мышь):
            if self.мотивация_звук['работает1']:
                self.мотивация_звук['работает1'] = False
                self.мотивация_звук['детский голос как женщий потом мужской иди работает'].play(-1)
            
            if self.позиция_обратно:
                if self.кот1_позиция_y < 622:
                    self.позиция_обратно = False
                self.кот1_позиция_y -= (random.randint(2,3) * 200) * self.delta
            else:
                self.кот1_позиция_y += (random.randint(2,3) * 200) * self.delta
                if screen.get_rect().bottom - self.картинка_прикол['стоит кот'].get_height() + 30 < self.кот1_позиция_y:
                    self.позиция_обратно = True
        else:
            self.мотивация_звук['работает1'] = True
            self.позиция_обратно = True
            self.кот1_позиция_y = screen.get_rect().bottom - self.картинка_прикол['стоит кот'].get_height() + 30
            self.мотивация_звук['детский голос как женщий потом мужской иди работает'].stop()
        
    def запускает(self):
        while self.программ_работает:
            self.delta = self.clock.tick(0) / 1000
            screen.fill((30,30,30))
            
            self.работает()
            
            pygame.display.update()
        pygame.quit()

def Sound(file):
    return pygame.mixer.Sound(path(file))

def image(file):
    return pygame.image.load(path(file)).convert_alpha()

def path(file):
    try: put = sys._MEIPASS
    except: put = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(put + file)
    

pygame.init()
pygame.mixer.init()
info = pygame.display.Info()
screen = pygame.display.set_mode((info.current_w,info.current_h),NOFRAME | FULLSCREEN | SCALED)

мотивация_кот = Мотивация_кот()
мотивация_кот.запускает()
sys.exit()