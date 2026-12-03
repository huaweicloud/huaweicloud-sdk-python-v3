# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class AttachNodeVolumeRequestBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'volume_id': 'str',
        'delete_on_termination': 'bool'
    }

    attribute_map = {
        'volume_id': 'volume_id',
        'delete_on_termination': 'delete_on_termination'
    }

    def __init__(self, volume_id=None, delete_on_termination=None):
        r"""AttachNodeVolumeRequestBody

        The model defined in huaweicloud sdk

        :param volume_id: **参数解释** : 磁盘ID。 **约束限制** : 不涉及。 **取值范围** : UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值** : 不涉及。 
        :type volume_id: str
        :param delete_on_termination: **参数解释** : 是否随实例释放。 **约束限制** : 不涉及。 **取值范围** :  - true - false  **默认取值** : false。 
        :type delete_on_termination: bool
        """
        
        

        self._volume_id = None
        self._delete_on_termination = None
        self.discriminator = None

        self.volume_id = volume_id
        if delete_on_termination is not None:
            self.delete_on_termination = delete_on_termination

    @property
    def volume_id(self):
        r"""Gets the volume_id of this AttachNodeVolumeRequestBody.

        **参数解释** : 磁盘ID。 **约束限制** : 不涉及。 **取值范围** : UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值** : 不涉及。 

        :return: The volume_id of this AttachNodeVolumeRequestBody.
        :rtype: str
        """
        return self._volume_id

    @volume_id.setter
    def volume_id(self, volume_id):
        r"""Sets the volume_id of this AttachNodeVolumeRequestBody.

        **参数解释** : 磁盘ID。 **约束限制** : 不涉及。 **取值范围** : UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值** : 不涉及。 

        :param volume_id: The volume_id of this AttachNodeVolumeRequestBody.
        :type volume_id: str
        """
        self._volume_id = volume_id

    @property
    def delete_on_termination(self):
        r"""Gets the delete_on_termination of this AttachNodeVolumeRequestBody.

        **参数解释** : 是否随实例释放。 **约束限制** : 不涉及。 **取值范围** :  - true - false  **默认取值** : false。 

        :return: The delete_on_termination of this AttachNodeVolumeRequestBody.
        :rtype: bool
        """
        return self._delete_on_termination

    @delete_on_termination.setter
    def delete_on_termination(self, delete_on_termination):
        r"""Sets the delete_on_termination of this AttachNodeVolumeRequestBody.

        **参数解释** : 是否随实例释放。 **约束限制** : 不涉及。 **取值范围** :  - true - false  **默认取值** : false。 

        :param delete_on_termination: The delete_on_termination of this AttachNodeVolumeRequestBody.
        :type delete_on_termination: bool
        """
        self._delete_on_termination = delete_on_termination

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
        if not isinstance(other, AttachNodeVolumeRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
