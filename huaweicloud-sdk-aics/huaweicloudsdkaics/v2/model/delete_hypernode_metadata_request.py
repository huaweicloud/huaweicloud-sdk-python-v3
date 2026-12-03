# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class DeleteHypernodeMetadataRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'hypernode_id': 'str',
        'key': 'str'
    }

    attribute_map = {
        'hypernode_id': 'hypernode_id',
        'key': 'key'
    }

    def __init__(self, hypernode_id=None, key=None):
        r"""DeleteHypernodeMetadataRequest

        The model defined in huaweicloud sdk

        :param hypernode_id: **参数解释**: 超节点唯一标识UUID。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 
        :type hypernode_id: str
        :param key: **参数解释** : 元数据键。 **约束限制** : 不允许传入以_sys_开头的key或系统保留key值。 **取值范围** : 长度1-200，只能由英文字母、数字及\&quot;_\&quot;、\&quot;-\&quot;、\&quot;.\&quot;、\&quot;:\&quot;组成。 **默认取值** : 不涉及。 
        :type key: str
        """
        
        

        self._hypernode_id = None
        self._key = None
        self.discriminator = None

        self.hypernode_id = hypernode_id
        self.key = key

    @property
    def hypernode_id(self):
        r"""Gets the hypernode_id of this DeleteHypernodeMetadataRequest.

        **参数解释**: 超节点唯一标识UUID。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 

        :return: The hypernode_id of this DeleteHypernodeMetadataRequest.
        :rtype: str
        """
        return self._hypernode_id

    @hypernode_id.setter
    def hypernode_id(self, hypernode_id):
        r"""Sets the hypernode_id of this DeleteHypernodeMetadataRequest.

        **参数解释**: 超节点唯一标识UUID。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 

        :param hypernode_id: The hypernode_id of this DeleteHypernodeMetadataRequest.
        :type hypernode_id: str
        """
        self._hypernode_id = hypernode_id

    @property
    def key(self):
        r"""Gets the key of this DeleteHypernodeMetadataRequest.

        **参数解释** : 元数据键。 **约束限制** : 不允许传入以_sys_开头的key或系统保留key值。 **取值范围** : 长度1-200，只能由英文字母、数字及\"_\"、\"-\"、\".\"、\":\"组成。 **默认取值** : 不涉及。 

        :return: The key of this DeleteHypernodeMetadataRequest.
        :rtype: str
        """
        return self._key

    @key.setter
    def key(self, key):
        r"""Sets the key of this DeleteHypernodeMetadataRequest.

        **参数解释** : 元数据键。 **约束限制** : 不允许传入以_sys_开头的key或系统保留key值。 **取值范围** : 长度1-200，只能由英文字母、数字及\"_\"、\"-\"、\".\"、\":\"组成。 **默认取值** : 不涉及。 

        :param key: The key of this DeleteHypernodeMetadataRequest.
        :type key: str
        """
        self._key = key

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
        if not isinstance(other, DeleteHypernodeMetadataRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
