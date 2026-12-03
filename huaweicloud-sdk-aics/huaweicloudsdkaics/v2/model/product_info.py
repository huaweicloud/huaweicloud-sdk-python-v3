# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ProductInfo:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'charge_mode': 'str',
        'service_type': 'str',
        'resource_type': 'str',
        'resource_spec_code': 'str'
    }

    attribute_map = {
        'charge_mode': 'charge_mode',
        'service_type': 'service_type',
        'resource_type': 'resource_type',
        'resource_spec_code': 'resource_spec_code'
    }

    def __init__(self, charge_mode=None, service_type=None, resource_type=None, resource_spec_code=None):
        r"""ProductInfo

        The model defined in huaweicloud sdk

        :param charge_mode: **参数解释**: 超节点规格&amp;节点规格支持的计费模式，用于确定资源的付费方式。 **取值范围**:  - prePaid: 包周期计费 - postPaid: 按需计费 - prePaid,postPaid: 同时支持包周期和按需计费 
        :type charge_mode: str
        :param service_type: **参数解释**: 服务类型，用于标识该规格所属的服务类别。 **取值范围**: 长度1-64，只能由英文字母、数字及\&quot;_\&quot;、\&quot;-\&quot;、\&quot;.\&quot;组成。 
        :type service_type: str
        :param resource_type: **参数解释**: 资源类型，用于标识该规格对应的资源类别。 **取值范围**: 长度1-64，只能由英文字母、数字及\&quot;_\&quot;、\&quot;-\&quot;、\&quot;.\&quot;组成。 
        :type resource_type: str
        :param resource_spec_code: **参数解释**: 资源规格编码，用于在计费系统中唯一标识该规格对应的资源规格。 **取值范围**: 长度1-64，只能由英文字母、数字及\&quot;_\&quot;、\&quot;-\&quot;、\&quot;.\&quot;组成。 
        :type resource_spec_code: str
        """
        
        

        self._charge_mode = None
        self._service_type = None
        self._resource_type = None
        self._resource_spec_code = None
        self.discriminator = None

        self.charge_mode = charge_mode
        self.service_type = service_type
        self.resource_type = resource_type
        self.resource_spec_code = resource_spec_code

    @property
    def charge_mode(self):
        r"""Gets the charge_mode of this ProductInfo.

        **参数解释**: 超节点规格&节点规格支持的计费模式，用于确定资源的付费方式。 **取值范围**:  - prePaid: 包周期计费 - postPaid: 按需计费 - prePaid,postPaid: 同时支持包周期和按需计费 

        :return: The charge_mode of this ProductInfo.
        :rtype: str
        """
        return self._charge_mode

    @charge_mode.setter
    def charge_mode(self, charge_mode):
        r"""Sets the charge_mode of this ProductInfo.

        **参数解释**: 超节点规格&节点规格支持的计费模式，用于确定资源的付费方式。 **取值范围**:  - prePaid: 包周期计费 - postPaid: 按需计费 - prePaid,postPaid: 同时支持包周期和按需计费 

        :param charge_mode: The charge_mode of this ProductInfo.
        :type charge_mode: str
        """
        self._charge_mode = charge_mode

    @property
    def service_type(self):
        r"""Gets the service_type of this ProductInfo.

        **参数解释**: 服务类型，用于标识该规格所属的服务类别。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 

        :return: The service_type of this ProductInfo.
        :rtype: str
        """
        return self._service_type

    @service_type.setter
    def service_type(self, service_type):
        r"""Sets the service_type of this ProductInfo.

        **参数解释**: 服务类型，用于标识该规格所属的服务类别。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 

        :param service_type: The service_type of this ProductInfo.
        :type service_type: str
        """
        self._service_type = service_type

    @property
    def resource_type(self):
        r"""Gets the resource_type of this ProductInfo.

        **参数解释**: 资源类型，用于标识该规格对应的资源类别。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 

        :return: The resource_type of this ProductInfo.
        :rtype: str
        """
        return self._resource_type

    @resource_type.setter
    def resource_type(self, resource_type):
        r"""Sets the resource_type of this ProductInfo.

        **参数解释**: 资源类型，用于标识该规格对应的资源类别。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 

        :param resource_type: The resource_type of this ProductInfo.
        :type resource_type: str
        """
        self._resource_type = resource_type

    @property
    def resource_spec_code(self):
        r"""Gets the resource_spec_code of this ProductInfo.

        **参数解释**: 资源规格编码，用于在计费系统中唯一标识该规格对应的资源规格。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 

        :return: The resource_spec_code of this ProductInfo.
        :rtype: str
        """
        return self._resource_spec_code

    @resource_spec_code.setter
    def resource_spec_code(self, resource_spec_code):
        r"""Sets the resource_spec_code of this ProductInfo.

        **参数解释**: 资源规格编码，用于在计费系统中唯一标识该规格对应的资源规格。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 

        :param resource_spec_code: The resource_spec_code of this ProductInfo.
        :type resource_spec_code: str
        """
        self._resource_spec_code = resource_spec_code

    def to_dict(self):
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
        if not isinstance(other, ProductInfo):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
