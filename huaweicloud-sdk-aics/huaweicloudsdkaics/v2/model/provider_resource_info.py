# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ProviderResourceInfo:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'instance_type': 'str',
        'instance_id': 'str'
    }

    attribute_map = {
        'instance_type': 'instance_type',
        'instance_id': 'instance_id'
    }

    def __init__(self, instance_type=None, instance_id=None):
        r"""ProviderResourceInfo

        The model defined in huaweicloud sdk

        :param instance_type: **参数解释**: 节点服务器类型。 **取值范围**:  - ECS：云服务器。 
        :type instance_type: str
        :param instance_id: **参数解释** : 服务器所属的HPS对应的ECS资源ID。 **取值范围** : 不涉及。 
        :type instance_id: str
        """
        
        

        self._instance_type = None
        self._instance_id = None
        self.discriminator = None

        if instance_type is not None:
            self.instance_type = instance_type
        if instance_id is not None:
            self.instance_id = instance_id

    @property
    def instance_type(self):
        r"""Gets the instance_type of this ProviderResourceInfo.

        **参数解释**: 节点服务器类型。 **取值范围**:  - ECS：云服务器。 

        :return: The instance_type of this ProviderResourceInfo.
        :rtype: str
        """
        return self._instance_type

    @instance_type.setter
    def instance_type(self, instance_type):
        r"""Sets the instance_type of this ProviderResourceInfo.

        **参数解释**: 节点服务器类型。 **取值范围**:  - ECS：云服务器。 

        :param instance_type: The instance_type of this ProviderResourceInfo.
        :type instance_type: str
        """
        self._instance_type = instance_type

    @property
    def instance_id(self):
        r"""Gets the instance_id of this ProviderResourceInfo.

        **参数解释** : 服务器所属的HPS对应的ECS资源ID。 **取值范围** : 不涉及。 

        :return: The instance_id of this ProviderResourceInfo.
        :rtype: str
        """
        return self._instance_id

    @instance_id.setter
    def instance_id(self, instance_id):
        r"""Sets the instance_id of this ProviderResourceInfo.

        **参数解释** : 服务器所属的HPS对应的ECS资源ID。 **取值范围** : 不涉及。 

        :param instance_id: The instance_id of this ProviderResourceInfo.
        :type instance_id: str
        """
        self._instance_id = instance_id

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
        if not isinstance(other, ProviderResourceInfo):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
