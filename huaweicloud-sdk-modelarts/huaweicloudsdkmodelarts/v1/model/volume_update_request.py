# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class VolumeUpdateRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'mount_options': 'list[str]'
    }

    attribute_map = {
        'mount_options': 'mount_options'
    }

    def __init__(self, mount_options=None):
        r"""VolumeUpdateRequest

        The model defined in huaweicloud sdk

        :param mount_options: **参数解释**：挂载参数列表。 **约束限制**：相同文件系统（OBS桶/并行文件系统/SFS Turbo）的工作目录挂载和扩展存储挂载点，挂载参数必须一致 **取值范围**：不涉及。 **默认取值**：空。
        :type mount_options: list[str]
        """
        
        

        self._mount_options = None
        self.discriminator = None

        if mount_options is not None:
            self.mount_options = mount_options

    @property
    def mount_options(self):
        r"""Gets the mount_options of this VolumeUpdateRequest.

        **参数解释**：挂载参数列表。 **约束限制**：相同文件系统（OBS桶/并行文件系统/SFS Turbo）的工作目录挂载和扩展存储挂载点，挂载参数必须一致 **取值范围**：不涉及。 **默认取值**：空。

        :return: The mount_options of this VolumeUpdateRequest.
        :rtype: list[str]
        """
        return self._mount_options

    @mount_options.setter
    def mount_options(self, mount_options):
        r"""Sets the mount_options of this VolumeUpdateRequest.

        **参数解释**：挂载参数列表。 **约束限制**：相同文件系统（OBS桶/并行文件系统/SFS Turbo）的工作目录挂载和扩展存储挂载点，挂载参数必须一致 **取值范围**：不涉及。 **默认取值**：空。

        :param mount_options: The mount_options of this VolumeUpdateRequest.
        :type mount_options: list[str]
        """
        self._mount_options = mount_options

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
        if not isinstance(other, VolumeUpdateRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
