import pygame
import moderngl
import numpy as np
import struct
import math

# Configuration
WINDOW_SIZE = (800, 600)
FPS = 60

def create_disk_texture(ctx, size=512):
    """Generates a procedural accretion disk texture."""
    # Create a numpy array for the texture
    # Pattern: Concentric rings with noise
    x = np.linspace(-1, 1, size)
    y = np.linspace(-1, 1, size)
    xx, yy = np.meshgrid(x, y)
    r = np.sqrt(xx**2 + yy**2)
    
    # Base color (Temperature gradient)
    # Center: White/Blue -> Edge: Red/Black
    
    # Mask for disk area (0.2 to 1.0 radius in texture space)
    mask = (r > 0.2) & (r < 1.0)
    
    # Generate rings
    rings = np.sin(r * 50.0) * 0.5 + 0.5
    noise = np.random.rand(size, size) * 0.2
    
    # Color channels
    # Hotter near center
    red = np.clip(1.0 - r + rings * 0.2 + noise, 0, 1)
    green = np.clip(0.8 - r * 1.5 + rings * 0.1, 0, 1)
    blue = np.clip(0.6 - r * 2.0, 0, 1)
    
    # Alpha/Intensity
    intensity = mask.astype(float) * (1.0 - r*0.5)
    
    data = np.dstack((red * intensity, green * intensity, blue * intensity)).astype('f4')
    
    # Convert to bytes
    texture_data = (data * 255).astype('u1').tobytes()
    
    texture = ctx.texture((size, size), 3, texture_data)
    texture.build_mipmaps()
    texture.filter = (moderngl.LINEAR_MIPMAP_LINEAR, moderngl.LINEAR)
    return texture

def main():
    pygame.init()
    pygame.display.set_mode(WINDOW_SIZE, pygame.DOUBLEBUF | pygame.OPENGL)
    pygame.display.set_caption("Black Hole Simulation")
    
    # Create ModernGL context
    ctx = moderngl.create_context()
    
    # Load Shaders
    try:
        with open('vertex_shader.glsl', 'r') as f:
            vertex_src = f.read()
        with open('fragment_shader.glsl', 'r') as f:
            fragment_src = f.read()
        
        prog = ctx.program(vertex_shader=vertex_src, fragment_shader=fragment_src)
    except Exception as e:
        print(f"Shader Error: {e}")
        pygame.quit()
        return

    # Quad Geometry (Full screen)
    vertices = np.array([
        -1.0, -1.0,
         1.0, -1.0,
        -1.0,  1.0,
         1.0,  1.0,
    ], dtype='f4')
    
    vbo = ctx.buffer(vertices.tobytes())
    vao = ctx.simple_vertex_array(prog, vbo, 'in_vert')
    
    # Texture
    disk_tex = create_disk_texture(ctx)
    disk_tex.use(location=0)
    prog['u_disk_tex'].value = 0
    
    # Simulation State
    rs = 1.0
    cam_pos = np.array([0.0, 5.0, -15.0], dtype='f4') # Elevated and back
    cam_speed = 0.5
    clock = pygame.time.Clock()
    
    # Uniforms
    if 'u_aspect' in prog:
        prog['u_aspect'].value = WINDOW_SIZE[0] / WINDOW_SIZE[1]
    
    running = True
    while running:
        dt = clock.tick(FPS) / 1000.0
        
        # Event Handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_EQUALS or event.key == pygame.K_PLUS:
                    rs += 0.1
                    print(f"Rs: {rs:.2f}")
                elif event.key == pygame.K_MINUS:
                    rs = max(0.1, rs - 0.1)
                    print(f"Rs: {rs:.2f}")

        # Camera Control
        move_speed = cam_speed * dt * 10.0 # Adjust speed factor
        
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            cam_pos[2] += move_speed # Forward (towards Z=0)
        if keys[pygame.K_s]:
            cam_pos[2] -= move_speed
        if keys[pygame.K_a]:
            cam_pos[0] -= move_speed
        if keys[pygame.K_d]:
            cam_pos[0] += move_speed
        if keys[pygame.K_SPACE]:
            cam_pos[1] += move_speed
        if keys[pygame.K_LSHIFT]:
            cam_pos[1] -= move_speed
            
        # Update Uniforms
        if 'u_rs' in prog:
            prog['u_rs'].value = rs
        if 'u_cam_pos' in prog:
            prog['u_cam_pos'].value = tuple(cam_pos)
        if 'u_time' in prog:
            prog['u_time'].value = pygame.time.get_ticks() / 1000.0
            
        # Render
        ctx.clear(0.0, 0.0, 0.0)
        vao.render(moderngl.TRIANGLE_STRIP)
        pygame.display.flip()
        
    pygame.quit()

if __name__ == "__main__":
    main()
