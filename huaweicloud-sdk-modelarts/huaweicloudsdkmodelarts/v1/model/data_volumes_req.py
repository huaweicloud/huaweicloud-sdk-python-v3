# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class DataVolumesReq:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'category': 'str',
        'mount_path': 'str',
        'uri': 'str',
        'efs_id': 'str',
        'read_only': 'bool',
        'mount_options': 'list[str]'
    }

    attribute_map = {
        'category': 'category',
        'mount_path': 'mount_path',
        'uri': 'uri',
        'efs_id': 'efs_id',
        'read_only': 'read_only',
        'mount_options': 'mount_options'
    }

    def __init__(self, category=None, mount_path=None, uri=None, efs_id=None, read_only=None, mount_options=None):
        r"""DataVolumesReq

        The model defined in huaweicloud sdk

        :param category: **参数解释**：动态挂载存储类型。 **约束限制**：不涉及。 **取值范围**：枚举类型，取值如下： - OBS：对象存储OBS - 对象桶 - OBSFS：对象存储OBS - 并行文件系统  **默认取值**：无。
        :type category: str
        :param mount_path: **参数解释**：在Notebook实例中挂载的路径。 **约束限制**：必须是/data目录的子目录。 **取值范围**：限制长度为256个字符，必须在Notebook的/data/的子目录下。 **默认取值**：无。
        :type mount_path: str
        :param uri: **参数解释**：存储路径，示例：obs://modelarts/notebook/ **约束限制**：并行文件系统中合法的挂载路径。 **取值范围**：限制长度为256个字符。 **默认取值**：不涉及。
        :type uri: str
        :param efs_id: **参数解释**：高性能弹性文件服务SFS Turbo实例id。 **约束限制**：若category字段为EFS，则此字段必填。 **取值范围**：合法UUID类型。 **默认取值**：无
        :type efs_id: str
        :param read_only: **参数解释**：是否以只读方式挂载。true：挂载点只读; false：挂载点可读写。 **约束限制**：不涉及。 **默认取值**：无。
        :type read_only: bool
        :param mount_options: **参数解释**：挂载参数列表。 **约束限制**：不涉及。 **默认取值**：无。
        :type mount_options: list[str]
        """
        
        

        self._category = None
        self._mount_path = None
        self._uri = None
        self._efs_id = None
        self._read_only = None
        self._mount_options = None
        self.discriminator = None

        self.category = category
        self.mount_path = mount_path
        self.uri = uri
        if efs_id is not None:
            self.efs_id = efs_id
        if read_only is not None:
            self.read_only = read_only
        if mount_options is not None:
            self.mount_options = mount_options

    @property
    def category(self):
        r"""Gets the category of this DataVolumesReq.

        **参数解释**：动态挂载存储类型。 **约束限制**：不涉及。 **取值范围**：枚举类型，取值如下： - OBS：对象存储OBS - 对象桶 - OBSFS：对象存储OBS - 并行文件系统  **默认取值**：无。

        :return: The category of this DataVolumesReq.
        :rtype: str
        """
        return self._category

    @category.setter
    def category(self, category):
        r"""Sets the category of this DataVolumesReq.

        **参数解释**：动态挂载存储类型。 **约束限制**：不涉及。 **取值范围**：枚举类型，取值如下： - OBS：对象存储OBS - 对象桶 - OBSFS：对象存储OBS - 并行文件系统  **默认取值**：无。

        :param category: The category of this DataVolumesReq.
        :type category: str
        """
        self._category = category

    @property
    def mount_path(self):
        r"""Gets the mount_path of this DataVolumesReq.

        **参数解释**：在Notebook实例中挂载的路径。 **约束限制**：必须是/data目录的子目录。 **取值范围**：限制长度为256个字符，必须在Notebook的/data/的子目录下。 **默认取值**：无。

        :return: The mount_path of this DataVolumesReq.
        :rtype: str
        """
        return self._mount_path

    @mount_path.setter
    def mount_path(self, mount_path):
        r"""Sets the mount_path of this DataVolumesReq.

        **参数解释**：在Notebook实例中挂载的路径。 **约束限制**：必须是/data目录的子目录。 **取值范围**：限制长度为256个字符，必须在Notebook的/data/的子目录下。 **默认取值**：无。

        :param mount_path: The mount_path of this DataVolumesReq.
        :type mount_path: str
        """
        self._mount_path = mount_path

    @property
    def uri(self):
        r"""Gets the uri of this DataVolumesReq.

        **参数解释**：存储路径，示例：obs://modelarts/notebook/ **约束限制**：并行文件系统中合法的挂载路径。 **取值范围**：限制长度为256个字符。 **默认取值**：不涉及。

        :return: The uri of this DataVolumesReq.
        :rtype: str
        """
        return self._uri

    @uri.setter
    def uri(self, uri):
        r"""Sets the uri of this DataVolumesReq.

        **参数解释**：存储路径，示例：obs://modelarts/notebook/ **约束限制**：并行文件系统中合法的挂载路径。 **取值范围**：限制长度为256个字符。 **默认取值**：不涉及。

        :param uri: The uri of this DataVolumesReq.
        :type uri: str
        """
        self._uri = uri

    @property
    def efs_id(self):
        r"""Gets the efs_id of this DataVolumesReq.

        **参数解释**：高性能弹性文件服务SFS Turbo实例id。 **约束限制**：若category字段为EFS，则此字段必填。 **取值范围**：合法UUID类型。 **默认取值**：无

        :return: The efs_id of this DataVolumesReq.
        :rtype: str
        """
        return self._efs_id

    @efs_id.setter
    def efs_id(self, efs_id):
        r"""Sets the efs_id of this DataVolumesReq.

        **参数解释**：高性能弹性文件服务SFS Turbo实例id。 **约束限制**：若category字段为EFS，则此字段必填。 **取值范围**：合法UUID类型。 **默认取值**：无

        :param efs_id: The efs_id of this DataVolumesReq.
        :type efs_id: str
        """
        self._efs_id = efs_id

    @property
    def read_only(self):
        r"""Gets the read_only of this DataVolumesReq.

        **参数解释**：是否以只读方式挂载。true：挂载点只读; false：挂载点可读写。 **约束限制**：不涉及。 **默认取值**：无。

        :return: The read_only of this DataVolumesReq.
        :rtype: bool
        """
        return self._read_only

    @read_only.setter
    def read_only(self, read_only):
        r"""Sets the read_only of this DataVolumesReq.

        **参数解释**：是否以只读方式挂载。true：挂载点只读; false：挂载点可读写。 **约束限制**：不涉及。 **默认取值**：无。

        :param read_only: The read_only of this DataVolumesReq.
        :type read_only: bool
        """
        self._read_only = read_only

    @property
    def mount_options(self):
        r"""Gets the mount_options of this DataVolumesReq.

        **参数解释**：挂载参数列表。 **约束限制**：不涉及。 **默认取值**：无。

        :return: The mount_options of this DataVolumesReq.
        :rtype: list[str]
        """
        return self._mount_options

    @mount_options.setter
    def mount_options(self, mount_options):
        r"""Sets the mount_options of this DataVolumesReq.

        **参数解释**：挂载参数列表。 **约束限制**：不涉及。 **默认取值**：无。

        :param mount_options: The mount_options of this DataVolumesReq.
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
        if not isinstance(other, DataVolumesReq):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
