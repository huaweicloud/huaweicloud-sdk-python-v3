# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ShowMetricDisplayConfigResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'storage_region': 'str'
    }

    attribute_map = {
        'storage_region': 'storage_region'
    }

    def __init__(self, storage_region=None):
        r"""ShowMetricDisplayConfigResponse

        The model defined in huaweicloud sdk

        :param storage_region: **参数解释** 指标数据是否存储在当前区域。 **取值范围** - local：指标数据存储在当前区域。 - remote：指标数据存储不在当前区域[，请前往新加坡查看指标数据](tag:hk)。 - none：未对接CES,无相关数据。 
        :type storage_region: str
        """
        
        super().__init__()

        self._storage_region = None
        self.discriminator = None

        if storage_region is not None:
            self.storage_region = storage_region

    @property
    def storage_region(self):
        r"""Gets the storage_region of this ShowMetricDisplayConfigResponse.

        **参数解释** 指标数据是否存储在当前区域。 **取值范围** - local：指标数据存储在当前区域。 - remote：指标数据存储不在当前区域[，请前往新加坡查看指标数据](tag:hk)。 - none：未对接CES,无相关数据。 

        :return: The storage_region of this ShowMetricDisplayConfigResponse.
        :rtype: str
        """
        return self._storage_region

    @storage_region.setter
    def storage_region(self, storage_region):
        r"""Sets the storage_region of this ShowMetricDisplayConfigResponse.

        **参数解释** 指标数据是否存储在当前区域。 **取值范围** - local：指标数据存储在当前区域。 - remote：指标数据存储不在当前区域[，请前往新加坡查看指标数据](tag:hk)。 - none：未对接CES,无相关数据。 

        :param storage_region: The storage_region of this ShowMetricDisplayConfigResponse.
        :type storage_region: str
        """
        self._storage_region = storage_region

    def to_dict(self):
        import warnings
        warnings.warn("ShowMetricDisplayConfigResponse.to_dict() is deprecated and no longer maintained, "
                      "use to_json_object() to get the response content.", DeprecationWarning)
        result = {}

        for attr, _ in self.openapi_types.items():
            value = getattr(self, attr)
            if isinstance(value, list):
                result[attr] = list(map(
                    lambda x: x.to_dict() if hasattr(x, "to_dict") else x,
                    value
                ))
            elif hasattr(value, "to_dict"):
                result[attr] = value.to_dict()
            elif isinstance(value, dict):
                result[attr] = dict(map(
                    lambda item: (item[0], item[1].to_dict())
                    if hasattr(item[1], "to_dict") else item,
                    value.items()
                ))
            else:
                if attr in self.sensitive_list:
                    result[attr] = "****"
                else:
                    result[attr] = value

        return result

    def to_str(self):
        """Returns the string representation of the model"""
        import simplejson as json
        return json.dumps(sanitize_for_serialization(self), ensure_ascii=False)

    def __repr__(self):
        """For `print`"""
        return self.to_str()

    def __eq__(self, other):
        """Returns true if both objects are equal"""
        if not isinstance(other, ShowMetricDisplayConfigResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
