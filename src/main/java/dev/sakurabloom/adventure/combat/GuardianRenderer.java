package dev.sakurabloom.adventure.combat;

import dev.sakurabloom.SakuraBloom;
import dev.sakurabloom.adventure.client.SpiritRenderer;
import net.minecraft.client.model.HierarchicalModel;
import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.renderer.entity.EntityRendererProvider;
import net.minecraft.util.Mth;
import net.neoforged.api.distmarker.Dist;
import net.neoforged.bus.api.SubscribeEvent;
import net.neoforged.fml.common.EventBusSubscriber;
import net.neoforged.neoforge.client.event.EntityRenderersEvent;

@EventBusSubscriber(modid = SakuraBloom.ID, value = Dist.CLIENT)
public final class GuardianRenderer {
    @SubscribeEvent public static void layers(EntityRenderersEvent.RegisterLayerDefinitions event) {
        for (var theme : Sanctum.values()) SpiritRenderer.registerLayer(event,theme.id+"_guardian");
        SpiritRenderer.registerLayer(event,"veil_sentinel");
    }

    @SubscribeEvent public static void renderers(EntityRenderersEvent.RegisterRenderers event) {
        for (var theme : Sanctum.values())
            event.registerEntityRenderer(theme.guardian.get(), ctx -> create(ctx,theme.id+"_guardian",theme));
        event.registerEntityRenderer(SpiritCombat.SENTINEL.get(), ctx -> create(ctx,"veil_sentinel",null));
    }

    private static SpiritRenderer<VeilGuardian> create(EntityRendererProvider.Context ctx,String name,Sanctum theme) {
        var model = new Model(ctx.bakeLayer(SpiritRenderer.layer(name)),theme);
        return new SpiritRenderer<>(ctx,model,name,theme==null ? 1F : 1.12F,theme==null ? .45F : .65F);
    }

    private static final class Model extends HierarchicalModel<VeilGuardian> {
        private final ModelPart root,body,head,armL,armR,legL,legR;
        private final Sanctum theme;
        Model(ModelPart root, Sanctum theme) {
            this.root=root;
            this.theme=theme;
            body=root.getChild("body");
            head=body.getChild("head");
            armL=body.getChild("armL"); armR=body.getChild("armR");
            legL=body.getChild("legL"); legR=body.getChild("legR");
        }
        @Override public ModelPart root() { return root; }
        @Override public void setupAnim(VeilGuardian entity,float walk,float stride,float age,float yaw,float pitch) {
            root.getAllParts().forEach(ModelPart::resetPose);
            float swing=Mth.cos(walk*.64F)*stride;
            float breath=Mth.sin(age*.09F);
            head.yRot=Mth.clamp(yaw,-58,58)*Mth.DEG_TO_RAD;
            head.xRot=pitch*Mth.DEG_TO_RAD*.7F;
            legL.xRot+=swing*.76F; legR.xRot-=swing*.76F;
            armL.xRot-=swing*.50F; armR.xRot+=swing*.50F;
            armR.xRot -= Mth.sin(Mth.sqrt(attackTime)*Mth.PI)*1.4F;
            if (theme==Sanctum.LANTERN || theme==Sanctum.MOONLIT) {
                body.getChild("streamL").zRot+=breath*.07F+swing*.10F;
                body.getChild("streamR").zRot-=breath*.07F+swing*.10F;
            }
            if (theme==Sanctum.MOONLIT) {
                armR.xRot-=.24F+breath*.04F;
                body.xRot+=.08F;
            } else if (theme==Sanctum.ASHEN) {
                body.getChild("wingL").yRot+=breath*.12F;
                body.getChild("wingR").yRot-=breath*.12F;
                body.y-=.25F+breath*.25F;
            } else if (theme==Sanctum.VERMILION) {
                body.yRot+=swing*.13F;
                armR.xRot-=.16F;
            }
        }
    }
}
