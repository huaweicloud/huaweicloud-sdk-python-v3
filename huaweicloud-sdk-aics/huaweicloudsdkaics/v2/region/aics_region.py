# coding: utf-8

from huaweicloudsdkcore.region.region import Region
from huaweicloudsdkcore.region.provider import RegionProviderChain

class AicsRegion:
    _PROVIDER = RegionProviderChain.get_default_region_provider_chain("AICS")

    CN_NORTH_9 = Region("cn-north-9",
                        "https://aics.cn-north-9.myhuaweicloud.com")
    CN_NORTH_12 = Region("cn-north-12",
                        "https://aics.cn-north-12.myhuaweicloud.com")
    CN_EAST_4 = Region("cn-east-4",
                        "https://aics.cn-east-4.myhuaweicloud.com")
    CN_SOUTHWEST_2 = Region("cn-southwest-2",
                        "https://aics.cn-southwest-2.myhuaweicloud.com")

    static_fields = {
        "cn-north-9": CN_NORTH_9,
        "cn-north-12": CN_NORTH_12,
        "cn-east-4": CN_EAST_4,
        "cn-southwest-2": CN_SOUTHWEST_2,
    }

    @classmethod
    def value_of(cls, region_id, static_fields=None):
        if not region_id:
            raise KeyError("Unexpected empty parameter: region_id")

        fields = static_fields or cls.static_fields

        region = cls._PROVIDER.get_region(region_id)
        if region:
            return region

        if region_id in fields:
            return fields.get(region_id)

        raise KeyError("region_id '%s' is not in the following supported regions of service 'Aics': [%s]" % (
            region_id, ", ".join(sorted(fields.keys()))))
