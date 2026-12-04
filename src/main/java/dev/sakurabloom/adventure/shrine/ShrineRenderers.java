package dev.sakurabloom.adventure.shrine;

import com.mojang.blaze3d.vertex.PoseStack;
import dev.sakurabloom.SakuraBloom;
import dev.sakurabloom.adventure.client.SpiritRenderer;
import net.minecraft.client.model.geom.ModelLayers;
import net.minecraft.client.renderer.entity.EntityRendererProvider;
import net.minecraft.client.renderer.entity.MobRenderer;
import net.minecraft.resources.ResourceLocation;
import net.neoforged.api.distmarker.Dist;
import net.neoforged.bus.api.SubscribeEvent;
import net.neoforged.fml.common.EventBusSubscriber;
import net.neoforged.neoforge.client.event.EntityRenderersEvent;

@EventBusSubscriber(modid=SakuraBloom.ID, value=Dist.CLIENT)
public final class ShrineRenderers {
    private static final ResourceLocation MAIDEN_SKIN = SakuraBloom.id("textures/entity/shrine_maiden.png");
    @SubscribeEvent public static void layers(EntityRenderersEvent.RegisterLayerDefinitions event) {
        for (String id : new String[]{"dusk_fox","ink_wolf","gloom_hare"}) SpiritRenderer.registerLayer(event,id);
    }
    @SubscribeEvent public static void renderers(EntityRenderersEvent.RegisterRenderers event) {
        event.registerEntityRenderer(ShrineAdventure.FOX.get(),ctx -> beast(ctx,"dusk_fox",.67F,.35F));
        event.registerEntityRenderer(ShrineAdventure.WOLF.get(),ctx -> beast(ctx,"ink_wolf",.68F,.40F));
        event.registerEntityRenderer(ShrineAdventure.HARE.get(),ctx -> beast(ctx,"gloom_hare",.61F,.23F));
        event.registerEntityRenderer(ShrineAdventure.MAIDEN.get(),ctx -> new MobRenderer<ShrineMaiden,MaidenModel>(ctx,new MaidenModel(ctx.bakeLayer(ModelLayers.PLAYER_SLIM)),.45F) {
            @Override protected void scale(ShrineMaiden entity, PoseStack pose, float frame) { pose.scale(.9375F,.9375F,.9375F); }
            @Override public ResourceLocation getTextureLocation(ShrineMaiden entity) { return MAIDEN_SKIN; }
        });
    }

    private static SpiritRenderer<Yokai> beast(EntityRendererProvider.Context ctx,String name,float scale,float shadow) {
        var model = new YokaiModel(ctx.bakeLayer(SpiritRenderer.layer(name)));
        return new SpiritRenderer<>(ctx,model,name,scale,shadow);
    }
}
