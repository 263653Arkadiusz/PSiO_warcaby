import sys
import threading
import cv2
import pygame

# STREAM_URL = "http://10.181.128.72:8080/video" # ip webcam
STREAM_URL = "http://10.112.232.145:4747/video" # droidcam

latest_frame = None


def capture_loop():
    global latest_frame
    cap = cv2.VideoCapture(STREAM_URL)
    while True:
        ok, frame = cap.read()
        if ok:
            latest_frame = frame


def main():
    pygame.init()
    screen = pygame.display.set_mode((800, 600), pygame.RESIZABLE)
    pygame.display.set_caption("Analizator Warcabów")
    clock = pygame.time.Clock()

    threading.Thread(target=capture_loop, daemon=True).start()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        if latest_frame is not None:
            rgb = cv2.cvtColor(latest_frame, cv2.COLOR_BGR2RGB)
            surf = pygame.image.frombuffer(rgb.tobytes(), (rgb.shape[1], rgb.shape[0]), "RGB")
            screen.blit(pygame.transform.scale(surf, screen.get_size()), (0, 0))
        else:
            screen.fill((0, 0, 0))

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()


if __name__ == '__main__':
    main()