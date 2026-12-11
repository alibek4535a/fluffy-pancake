import pygame,sys,random,os
from pygame.locals import *

class Видео_монтаж():
    def __init__(self):
        self.расписание_соцсети_длиние = [
            {'youtube':False},
            {'vk':False},
            {'rutube':False},
        ]

        self.расписание_соцсети_коротка = [
            {'instagram':False},
            {'youtube':False},
            {'vk':False},
            {'rutube':False},
            {'тикток':False},
        ]

        self.выполнено_все_соцсети = {
            'таймер':0,
            'закрыть':False,
        }
        
        self.clock = pygame.time.Clock()
        self.delta = self.clock.tick(0) / 1000
        
        self.программ_работает = True
        
        self.выбирает_видео = True
        self.выбор_длиние_видео = False
        self.выбор_коротка_видео = False
        
        self.font = {
            'середина что нужно':pygame.font.SysFont(None,70),
            'выбирает видео':pygame.font.SysFont(None,100),
            'кнопка выбор':pygame.font.SysFont(None,50),
            'таблица левый':pygame.font.SysFont(None,80),
            'таблица вправо':pygame.font.SysFont(None,50),
            'выполнено':pygame.font.SysFont(None,100),
            'мотивация':pygame.font.SysFont(None,40),
        }
        self.mouse = 0
        self.пользоваться = False
        
        self.частиц = {
            'тип':[],
            'таймер':0,
        }
        
        self.картинка = {
            'красный':[],
            'зеленый':[],
            'голубой':[],
            'желтый':[],
            'розовый':[],
            'синий':[],
            'фиолетовый':[],
        }
        размер_картинка = 30
        for i in range(размер_картинка):
            готов_картинка = image('\картинка\красный.png')
            размер = 0.1 * i
            
            готов_картинка_машстаб = pygame.transform.scale(
            готов_картинка,(
            готов_картинка.get_rect().width * размер, 
            готов_картинка.get_height() * размер
            ))
            self.картинка['красный'].append(готов_картинка_машстаб)
        
        for i in range(размер_картинка):
            готов_картинка = image('\картинка\зеленый.png')
            размер = 0.1 * i
            
            готов_картинка_машстаб = pygame.transform.scale(
            готов_картинка,(
            готов_картинка.get_rect().width * размер, 
            готов_картинка.get_height() * размер
            ))
            self.картинка['зеленый'].append(готов_картинка_машстаб)
            
        for i in range(размер_картинка):
            готов_картинка = image('\картинка\голубой.png')
            размер = 0.1 * i
            
            готов_картинка_машстаб = pygame.transform.scale(
            готов_картинка,(
            готов_картинка.get_rect().width * размер, 
            готов_картинка.get_height() * размер
            ))
            self.картинка['голубой'].append(готов_картинка_машстаб)
        for i in range(размер_картинка):
            готов_картинка = image('\картинка\желтый.png')
            размер = 0.1 * i
            
            готов_картинка_машстаб = pygame.transform.scale(
            готов_картинка,(
            готов_картинка.get_rect().width * размер, 
            готов_картинка.get_height() * размер
            ))
            self.картинка['желтый'].append(готов_картинка_машстаб)
        for i in range(размер_картинка):
            готов_картинка = image('\картинка\розовый.png')
            размер = 0.1 * i
            
            готов_картинка_машстаб = pygame.transform.scale(
            готов_картинка,(
            готов_картинка.get_rect().width * размер, 
            готов_картинка.get_height() * размер
            ))
            self.картинка['розовый'].append(готов_картинка_машстаб)
        for i in range(размер_картинка):
            готов_картинка = image('\картинка\синий.png')
            размер = 0.1 * i
            
            готов_картинка_машстаб = pygame.transform.scale(
            готов_картинка,(
            готов_картинка.get_rect().width * размер, 
            готов_картинка.get_height() * размер
            ))
            self.картинка['синий'].append(готов_картинка_машстаб)
        for i in range(размер_картинка):
            готов_картинка = image('\картинка\фиолетовый.png')
            размер = 0.1 * i
            
            готов_картинка_машстаб = pygame.transform.scale(
            готов_картинка,(
            готов_картинка.get_rect().width * размер, 
            готов_картинка.get_height() * размер
            ))
            self.картинка['фиолетовый'].append(готов_картинка_машстаб)
        
        self.зделал = False
        
        self.видит_мотивация = {
            'задержка':0,
            'текст':'?',
        }
    
    def функция_выбор_видео(self):
        text = self.font['выбирает видео'].render('выбирай видео',True,(255,255,255))
        textrect = text.get_rect()
        textrect.centerx = screen.get_rect().centerx
        textrect.top = screen.get_rect().top + 250
        screen.blit(text,textrect)

        кнопка_коротка_видео = pygame.draw.rect(screen,(50,50,50),(screen.get_rect().centerx - 500 - 100, screen.get_rect().centery, 500, 100))
        
        text = self.font['кнопка выбор'].render('короткое видео',True,(255,255,255))
        textrect = text.get_rect()
        textrect.centerx = кнопка_коротка_видео.centerx
        textrect.centery = кнопка_коротка_видео.centery
        screen.blit(text,textrect)

        if кнопка_коротка_видео.collidepoint(self.mouse):
            pygame.draw.rect(screen,(255,255,0),(screen.get_rect().centerx - 500 - 100, screen.get_rect().centery, 500, 100),3)
            if self.пользоваться:
                self.пользоваться = False
                self.выбирает_видео = False
                self.выбор_коротка_видео = True
                
        кнопка_длиние_видео = pygame.draw.rect(screen,(50,50,50),(screen.get_rect().centerx + 100, screen.get_rect().centery, 500,100))
        
        text = self.font['кнопка выбор'].render('длинное видео',True,(255,255,255))
        textrect = text.get_rect()
        textrect.centerx = кнопка_длиние_видео.centerx
        textrect.centery = кнопка_длиние_видео.centery
        screen.blit(text,textrect)
        
        if кнопка_длиние_видео.collidepoint(self.mouse):
            pygame.draw.rect(screen,(255,255,0),(screen.get_rect().centerx + 100, screen.get_rect().centery, 500,100),3)
            if self.пользоваться:
                self.пользоваться = False
                self.выбирает_видео = False
                self.выбор_длиние_видео = True
        
    def коротка_видео(self):

        if not self.выполнено_все_соцсети['закрыть']:
            text = self.font['таблица вправо'].render('таблица',True,(255,255,255))
            textrect = text.get_rect()
            textrect.right = screen.get_rect().right - 10
            textrect.top = screen.get_rect().top + 10
            screen.blit(text,textrect)

            text = self.font['таблица вправо'].render('1. название',True,(200,200,200))
            textrect = text.get_rect()
            textrect.right = screen.get_rect().right - 10
            textrect.top = screen.get_rect().top + 10 + 40 + 10
            screen.blit(text,textrect)

            text = self.font['таблица вправо'].render('2. описание (не объязательно)',True,(200,200,200))
            textrect = text.get_rect()
            textrect.right = screen.get_rect().right - 10
            textrect.top = screen.get_rect().top + 10 + ((40 + 10) * 2)
            screen.blit(text,textrect)

            text = self.font['таблица вправо'].render('3. хештеги',True,(200,200,200))
            textrect = text.get_rect()
            textrect.right = screen.get_rect().right - 10
            textrect.top = screen.get_rect().top + 10 + ((40 + 10) * 3)
            screen.blit(text,textrect)

            text = self.font['таблица вправо'].render('4. если это про код GitHud',True,(200,200,200))
            textrect = text.get_rect()
            textrect.right = screen.get_rect().right - 10
            textrect.top = screen.get_rect().top + 10 + ((40 + 10) * 4)
            screen.blit(text,textrect)
            
            for i in range(len(self.расписание_соцсети_коротка)):
                
                цвета = (150,0,0)
                
                if list(self.расписание_соцсети_коротка[i].values())[0]:
                    цвета = (0,150,0)
                
                text = self.font['таблица левый'].render(f"{list(self.расписание_соцсети_коротка[i].keys())[0]}",True,цвета)
                textrect = text.get_rect()
                textrect.left = screen.get_rect().left + 50
                textrect.top = screen.get_rect().top + 30 + ((50 + 50) * i) 
                screen.blit(text,textrect)

                if not list(self.расписание_соцсети_коротка[i].values())[0]:
                    if self.зделал:
                        self.зделал = False
                        self.расписание_соцсети_коротка[i][list(self.расписание_соцсети_коротка[i].keys())[0]] = True
            
            for i in range(len(self.расписание_соцсети_коротка)):
                if not list(self.расписание_соцсети_коротка[i].values())[0]:
                    text = self.font['середина что нужно'].render(list(self.расписание_соцсети_коротка[i].keys())[0] + ' если уже зделал нажми enter',True,(255,255,255),(50,50,50))
                    textrect = text.get_rect()
                    textrect.centerx = screen.get_rect().centerx
                    textrect.centery = screen.get_rect().centery
                    screen.blit(text,textrect)
                    break
        
        if not self.выполнено_все_соцсети['закрыть']:
            все_зделал = True
            for i in range(len(self.расписание_соцсети_коротка)):
                if not list(self.расписание_соцсети_коротка[i].values())[0]:
                    все_зделал = False
                    
                    
            if все_зделал:
                self.выполнено_все_соцсети['таймер'] = pygame.time.get_ticks() + 3000
                self.выполнено_все_соцсети['закрыть'] = True
        
        if self.выполнено_все_соцсети['закрыть']:
            text = self.font['выполнено'].render('поздравляет вы все выполнено',True,(255,255,0))
            textrect = text.get_rect()
            textrect.centerx = screen.get_rect().centerx
            textrect.centery = screen.get_rect().centery
            screen.blit(text,textrect)
        
        if self.выполнено_все_соцсети['закрыть']:
            if self.выполнено_все_соцсети['таймер'] < pygame.time.get_ticks():
                self.программ_работает = False
        
    def длиние_видео(self):
        if not self.выполнено_все_соцсети['закрыть']:
            text = self.font['таблица вправо'].render('таблица',True,(255,255,255))
            textrect = text.get_rect()
            textrect.right = screen.get_rect().right - 10
            textrect.top = screen.get_rect().top + 10
            screen.blit(text,textrect)

            text = self.font['таблица вправо'].render('1. название',True,(200,200,200))
            textrect = text.get_rect()
            textrect.right = screen.get_rect().right - 10
            textrect.top = screen.get_rect().top + 10 + 40 + 10
            screen.blit(text,textrect)

            text = self.font['таблица вправо'].render('2. описание (не объязательно)',True,(200,200,200))
            textrect = text.get_rect()
            textrect.right = screen.get_rect().right - 10
            textrect.top = screen.get_rect().top + 10 + ((40 + 10) * 2)
            screen.blit(text,textrect)

            text = self.font['таблица вправо'].render('3. хештеги',True,(200,200,200))
            textrect = text.get_rect()
            textrect.right = screen.get_rect().right - 10
            textrect.top = screen.get_rect().top + 10 + ((40 + 10) * 3)
            screen.blit(text,textrect)

            text = self.font['таблица вправо'].render('4. если это про код GitHud',True,(200,200,200))
            textrect = text.get_rect()
            textrect.right = screen.get_rect().right - 10
            textrect.top = screen.get_rect().top + 10 + ((40 + 10) * 4)
            screen.blit(text,textrect)
            
            for i in range(len(self.расписание_соцсети_длиние)):
                
                цвета = (150,0,0)
                
                if list(self.расписание_соцсети_длиние[i].values())[0]:
                    цвета = (0,150,0)
                
                text = self.font['таблица левый'].render(f"{list(self.расписание_соцсети_длиние[i].keys())[0]}",True,цвета)
                textrect = text.get_rect()
                textrect.left = screen.get_rect().left + 50
                textrect.top = screen.get_rect().top + 30 + ((50 + 50) * i) 
                screen.blit(text,textrect)

                if not list(self.расписание_соцсети_длиние[i].values())[0]:
                    if self.зделал:
                        self.зделал = False
                        self.расписание_соцсети_длиние[i][list(self.расписание_соцсети_длиние[i].keys())[0]] = True
            
            for i in range(len(self.расписание_соцсети_длиние)):
                if not list(self.расписание_соцсети_длиние[i].values())[0]:
                    text = self.font['середина что нужно'].render(list(self.расписание_соцсети_длиние[i].keys())[0] + ' если уже зделал нажми enter',True,(255,255,255),(50,50,50))
                    textrect = text.get_rect()
                    textrect.centerx = screen.get_rect().centerx
                    textrect.centery = screen.get_rect().centery
                    screen.blit(text,textrect)
                    break
        
        if not self.выполнено_все_соцсети['закрыть']:
            все_зделал = True
            for i in range(len(self.расписание_соцсети_длиние)):
                if not list(self.расписание_соцсети_длиние[i].values())[0]:
                    все_зделал = False
                    
                    
            if все_зделал:
                self.выполнено_все_соцсети['таймер'] = pygame.time.get_ticks() + 3000
                self.выполнено_все_соцсети['закрыть'] = True
        
        if self.выполнено_все_соцсети['закрыть']:
            text = self.font['выполнено'].render('поздравляет вы все выполнено',True,(255,255,0))
            textrect = text.get_rect()
            textrect.centerx = screen.get_rect().centerx
            textrect.centery = screen.get_rect().centery
            screen.blit(text,textrect)
        
        if self.выполнено_все_соцсети['закрыть']:
            if self.выполнено_все_соцсети['таймер'] < pygame.time.get_ticks():
                self.программ_работает = False


    def мотивация(self):
        if self.видит_мотивация['задержка'] < pygame.time.get_ticks():
            self.видит_мотивация['задержка'] = pygame.time.get_ticks() + 3000
            текст = random.choice([
                'я тебя верю',
                'надо пахать',
                'не здаваться',
                'твой лучший друг это дисциплина',
                'так держать',
            ])
            self.видит_мотивация['текст'] = текст
        
        text = self.font['мотивация'].render(self.видит_мотивация['текст'],True,(200,200,0))
        textrect = text.get_rect()
        textrect.left = screen.get_rect().left + 10
        textrect.bottom = screen.get_rect().bottom - 10
        screen.blit(text,textrect)
    
    def экран_частиц(self):
        
        if self.частиц['таймер'] < pygame.time.get_ticks():
            self.частиц['таймер'] = pygame.time.get_ticks() + random.randint(0,50)
            
            выбор_цвета = random.choice(list(self.картинка.keys()))
            
            self.частиц['тип'].append({
                'x':random.randint(screen.get_rect().left,screen.get_rect().right),
                'y':random.randint(screen.get_rect().top,screen.get_rect().bottom),
                
                'speedx':random.choice([random.uniform(-0.5,0.1),random.uniform(0.1,0.5)]) * 200,
                'speedy':random.choice([random.uniform(-0.5,0.1),random.uniform(0.1,0.5)]) * 200,
                
                'таймер':0,
                'новый таймер':random.randint(50,200),
                'начинает картинка':0,
                'картинка обратно уменьшит':False,
                'картинка максиму':random.randint(0,len(self.картинка[выбор_цвета])-1),
                'картинка цвета':выбор_цвета,
            })
        
        for i in self.частиц['тип'][:]:
            
            if i['таймер'] < pygame.time.get_ticks():
                i['таймер'] = pygame.time.get_ticks() + i['новый таймер']
                if not i['картинка обратно уменьшит']:
                    if i['начинает картинка'] < len(self.картинка[i['картинка цвета']]) - 1:
                        i['начинает картинка'] += 1
                    else:i['картинка обратно уменьшит'] = True
                else:
                    if i['начинает картинка'] > 0:
                        i['начинает картинка'] -= 1
                
            
            i['x'] += i['speedx'] * self.delta
            i['y'] += i['speedy'] * self.delta

            screen.blit(self.картинка[i['картинка цвета']][i['начинает картинка']],(i['x'],i['y']))
            
            if i['x'] < screen.get_rect().left - self.картинка[i['картинка цвета']][i['начинает картинка']].get_width() or i['x'] > screen.get_rect().right:
                self.частиц['тип'].remove(i)
            elif i['y'] < screen.get_rect().top - self.картинка[i['картинка цвета']][i['начинает картинка']].get_height() or i['y'] > screen.get_rect().bottom:
                self.частиц['тип'].remove(i)
            elif i['картинка обратно уменьшит']:
                if i['начинает картинка'] <= 0:
                    self.частиц['тип'].remove(i)
            
    
    def устройства(self):
        for i in pygame.event.get():
            if i.type == QUIT:
                self.программ_работает = False
            
            if i.type == KEYDOWN:
                if i.key == K_ESCAPE:
                    self.программ_работает = False
                
                if i.key == K_RETURN and not self.выбирает_видео:
                    self.зделал = True
            
            if i.type == KEYUP:
                if i.key == K_RETURN and not self.выбирает_видео:
                    self.зделал = False
                    
            
            if i.type == MOUSEBUTTONDOWN:
                if i.button == 1:
                    self.пользоваться = True
            
            if i.type == MOUSEBUTTONUP:
                if i.button == 1:
                    self.пользоваться = False
        
        self.mouse = pygame.mouse.get_pos()
        
    def запускает(self):
        while self.программ_работает:
            self.delta = self.clock.tick(0) / 1000
            
            screen.fill((20,20,20))
            
            self.мотивация()
            self.устройства()
            
            if self.выбирает_видео:
                self.функция_выбор_видео()
                
            elif self.выбор_длиние_видео:
                self.длиние_видео()
                
            elif self.выбор_коротка_видео:
                self.коротка_видео()

            self.экран_частиц()
            
            pygame.display.update()
        pygame.quit()


def path(file):
    try:
        путь = sys._MEIPASS
    except:
        путь = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(путь + file)

def image(file):
    f = pygame.image.load(path(file)).convert_alpha()
    return f

def sound(file):
    return pygame.mixer.Sound(path(file))


pygame.init()
info = pygame.display.Info()
screen = pygame.display.set_mode((info.current_w,info.current_h),NOFRAME | SCALED | FULLSCREEN)

видео_монтаж = Видео_монтаж()
видео_монтаж.запускает()