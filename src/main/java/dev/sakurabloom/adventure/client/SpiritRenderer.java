package dev.sakurabloom.adventure.client;

import com.mojang.blaze3d.vertex.PoseStack;
import dev.sakurabloom.SakuraBloom;
import net.minecraft.client.model.HierarchicalModel;
import net.minecraft.client.model.geom.ModelLayerLocation;
import net.minecraft.client.renderer.MultiBufferSource;
import net.minecraft.client.renderer.RenderType;
import net.minecraft.client.renderer.entity.EntityRendererProvider;
import net.minecraft.client.renderer.entity.MobRenderer;
import net.minecraft.client.renderer.entity.layers.EyesLayer;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.entity.Mob;
import net.neoforged.neoforge.client.event.EntityRenderersEvent;

public final class SpiritRenderer<T extends Mob> extends MobRenderer<T, HierarchicalModel<T>> {
    private final ResourceLocation texture;
    private final float scale;

    public SpiritRenderer(EntityRendererProvider.Context ctx, HierarchicalModel<T> model, String id, float scale, float shadow) {
        super(ctx, model, shadow);
        this.scale = scale;
        texture = SakuraBloom.id("textures/entity/" + id + ".png");
        RenderType glow = RenderType.eyes(SakuraBloom.id("textures/entity/" + id + "_eyes.png"));
        addLayer(new EyesLayer<T, HierarchicalModel<T>>(this) {
            @Override public RenderType renderType() { return glow; }
            @Override public void render(PoseStack pose, MultiBufferSource buffers, int light, T mob,
                    float walk, float stride, float frame, float age, float yaw, float pitch) {
                if (!mob.isInvisible()) super.render(pose,buffers,light,mob,walk,stride,frame,age,yaw,pitch);
            }
        });
    }

    public static ModelLayerLocation layer(String id) {
        return new ModelLayerLocation(SakuraBloom.id(id),"main");
    }

    public static void registerLayer(EntityRenderersEvent.RegisterLayerDefinitions event, String id) {
        event.registerLayerDefinition(layer(id), () -> BoxGeometry.bake(SakuraBloom.id("models/entity/"+id+".json")));
    }

    @Override public ResourceLocation getTextureLocation(T mob) { return texture; }
    @Override protected void scale(T mob, PoseStack pose, float frame) { pose.scale(scale,scale,scale); }
}
