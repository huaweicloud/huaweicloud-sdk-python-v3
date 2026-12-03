# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CreateClusterRequestBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'name': 'str',
        'availability_zone_id': 'str',
        'description': 'str'
    }

    attribute_map = {
        'name': 'name',
        'availability_zone_id': 'availability_zone_id',
        'description': 'description'
    }

    def __init__(self, name=None, availability_zone_id=None, description=None):
        r"""CreateClusterRequestBody

        The model defined in huaweicloud sdk

        :param name: **参数解释**: 集群名称。 **约束限制**: 用户的集群名称不可重复。 **取值范围**: 长度1-64，只能由英文字母、数字及\&quot;_\&quot;、\&quot;-\&quot;、\&quot;.\&quot;组成。 **默认取值**: 不涉及。 
        :type name: str
        :param availability_zone_id: **参数解释**: 可用区标识。 **约束限制**: 当前用户项目下的可用区ID。 **取值范围**: 长度1-256，只能由英文字母、数字及\&quot;_\&quot;、\&quot;-\&quot;、\&quot;.\&quot;组成。 **默认取值**: 不涉及。 
        :type availability_zone_id: str
        :param description: **参数解释**: 集群描述。 **约束限制**: 不涉及。 **取值范围**: 最长256字符。 **默认取值**: 不涉及。 
        :type description: str
        """
        
        

        self._name = None
        self._availability_zone_id = None
        self._description = None
        self.discriminator = None

        self.name = name
        self.availability_zone_id = availability_zone_id
        if description is not None:
            self.description = description

    @property
    def name(self):
        r"""Gets the name of this CreateClusterRequestBody.

        **参数解释**: 集群名称。 **约束限制**: 用户的集群名称不可重复。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 **默认取值**: 不涉及。 

        :return: The name of this CreateClusterRequestBody.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this CreateClusterRequestBody.

        **参数解释**: 集群名称。 **约束限制**: 用户的集群名称不可重复。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 **默认取值**: 不涉及。 

        :param name: The name of this CreateClusterRequestBody.
        :type name: str
        """
        self._name = name

    @property
    def availability_zone_id(self):
        r"""Gets the availability_zone_id of this CreateClusterRequestBody.

        **参数解释**: 可用区标识。 **约束限制**: 当前用户项目下的可用区ID。 **取值范围**: 长度1-256，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 **默认取值**: 不涉及。 

        :return: The availability_zone_id of this CreateClusterRequestBody.
        :rtype: str
        """
        return self._availability_zone_id

    @availability_zone_id.setter
    def availability_zone_id(self, availability_zone_id):
        r"""Sets the availability_zone_id of this CreateClusterRequestBody.

        **参数解释**: 可用区标识。 **约束限制**: 当前用户项目下的可用区ID。 **取值范围**: 长度1-256，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 **默认取值**: 不涉及。 

        :param availability_zone_id: The availability_zone_id of this CreateClusterRequestBody.
        :type availability_zone_id: str
        """
        self._availability_zone_id = availability_zone_id

    @property
    def description(self):
        r"""Gets the description of this CreateClusterRequestBody.

        **参数解释**: 集群描述。 **约束限制**: 不涉及。 **取值范围**: 最长256字符。 **默认取值**: 不涉及。 

        :return: The description of this CreateClusterRequestBody.
        :rtype: str
        """
        return self._description

    @description.setter
    def description(self, description):
        r"""Sets the description of this CreateClusterRequestBody.

        **参数解释**: 集群描述。 **约束限制**: 不涉及。 **取值范围**: 最长256字符。 **默认取值**: 不涉及。 

        :param description: The description of this CreateClusterRequestBody.
        :type description: str
        """
        self._description = description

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
        if not isinstance(other, CreateClusterRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
