# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class Image:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'image_id': 'str',
        'name': 'str',
        'arch': 'ArchEnum',
        'status': 'str',
        'platform': 'str',
        'os_version': 'str',
        'min_disk_size': 'int',
        'os_bit': 'str'
    }

    attribute_map = {
        'image_id': 'image_id',
        'name': 'name',
        'arch': 'arch',
        'status': 'status',
        'platform': 'platform',
        'os_version': 'os_version',
        'min_disk_size': 'min_disk_size',
        'os_bit': 'os_bit'
    }

    def __init__(self, image_id=None, name=None, arch=None, status=None, platform=None, os_version=None, min_disk_size=None, os_bit=None):
        r"""Image

        The model defined in huaweicloud sdk

        :param image_id: **参数解释** : IMS镜像ID。 **取值范围** : UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 
        :type image_id: str
        :param name: **参数解释**: 镜像名称。 **取值范围**: 长度为1-128个字符，支持中文、英文、数字及下划线（_）、中划线（-）、点（.），可包含空格，但首尾不能为空格。 
        :type name: str
        :param arch: 
        :type arch: :class:`huaweicloudsdkaics.v2.ArchEnum`
        :param status: **参数解释**: 镜像状态。 **取值范围**:  - ACTIVE：镜像可用。 - INACTIVE：镜像不可用。 
        :type status: str
        :param platform: **参数解释**: 镜像平台标识。 **取值范围**: 不涉及。 
        :type platform: str
        :param os_version: **参数解释**: 操作系统版本。 **取值范围**: 不涉及。 
        :type os_version: str
        :param min_disk_size: **参数解释**: 最小系统盘大小（GB）。 **取值范围**: 不涉及。 
        :type min_disk_size: int
        :param os_bit: **参数解释**: 操作系统位数。 **取值范围**: 32bit、64bit。 
        :type os_bit: str
        """
        
        

        self._image_id = None
        self._name = None
        self._arch = None
        self._status = None
        self._platform = None
        self._os_version = None
        self._min_disk_size = None
        self._os_bit = None
        self.discriminator = None

        if image_id is not None:
            self.image_id = image_id
        if name is not None:
            self.name = name
        if arch is not None:
            self.arch = arch
        if status is not None:
            self.status = status
        if platform is not None:
            self.platform = platform
        if os_version is not None:
            self.os_version = os_version
        if min_disk_size is not None:
            self.min_disk_size = min_disk_size
        if os_bit is not None:
            self.os_bit = os_bit

    @property
    def image_id(self):
        r"""Gets the image_id of this Image.

        **参数解释** : IMS镜像ID。 **取值范围** : UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 

        :return: The image_id of this Image.
        :rtype: str
        """
        return self._image_id

    @image_id.setter
    def image_id(self, image_id):
        r"""Sets the image_id of this Image.

        **参数解释** : IMS镜像ID。 **取值范围** : UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 

        :param image_id: The image_id of this Image.
        :type image_id: str
        """
        self._image_id = image_id

    @property
    def name(self):
        r"""Gets the name of this Image.

        **参数解释**: 镜像名称。 **取值范围**: 长度为1-128个字符，支持中文、英文、数字及下划线（_）、中划线（-）、点（.），可包含空格，但首尾不能为空格。 

        :return: The name of this Image.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this Image.

        **参数解释**: 镜像名称。 **取值范围**: 长度为1-128个字符，支持中文、英文、数字及下划线（_）、中划线（-）、点（.），可包含空格，但首尾不能为空格。 

        :param name: The name of this Image.
        :type name: str
        """
        self._name = name

    @property
    def arch(self):
        r"""Gets the arch of this Image.

        :return: The arch of this Image.
        :rtype: :class:`huaweicloudsdkaics.v2.ArchEnum`
        """
        return self._arch

    @arch.setter
    def arch(self, arch):
        r"""Sets the arch of this Image.

        :param arch: The arch of this Image.
        :type arch: :class:`huaweicloudsdkaics.v2.ArchEnum`
        """
        self._arch = arch

    @property
    def status(self):
        r"""Gets the status of this Image.

        **参数解释**: 镜像状态。 **取值范围**:  - ACTIVE：镜像可用。 - INACTIVE：镜像不可用。 

        :return: The status of this Image.
        :rtype: str
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this Image.

        **参数解释**: 镜像状态。 **取值范围**:  - ACTIVE：镜像可用。 - INACTIVE：镜像不可用。 

        :param status: The status of this Image.
        :type status: str
        """
        self._status = status

    @property
    def platform(self):
        r"""Gets the platform of this Image.

        **参数解释**: 镜像平台标识。 **取值范围**: 不涉及。 

        :return: The platform of this Image.
        :rtype: str
        """
        return self._platform

    @platform.setter
    def platform(self, platform):
        r"""Sets the platform of this Image.

        **参数解释**: 镜像平台标识。 **取值范围**: 不涉及。 

        :param platform: The platform of this Image.
        :type platform: str
        """
        self._platform = platform

    @property
    def os_version(self):
        r"""Gets the os_version of this Image.

        **参数解释**: 操作系统版本。 **取值范围**: 不涉及。 

        :return: The os_version of this Image.
        :rtype: str
        """
        return self._os_version

    @os_version.setter
    def os_version(self, os_version):
        r"""Sets the os_version of this Image.

        **参数解释**: 操作系统版本。 **取值范围**: 不涉及。 

        :param os_version: The os_version of this Image.
        :type os_version: str
        """
        self._os_version = os_version

    @property
    def min_disk_size(self):
        r"""Gets the min_disk_size of this Image.

        **参数解释**: 最小系统盘大小（GB）。 **取值范围**: 不涉及。 

        :return: The min_disk_size of this Image.
        :rtype: int
        """
        return self._min_disk_size

    @min_disk_size.setter
    def min_disk_size(self, min_disk_size):
        r"""Sets the min_disk_size of this Image.

        **参数解释**: 最小系统盘大小（GB）。 **取值范围**: 不涉及。 

        :param min_disk_size: The min_disk_size of this Image.
        :type min_disk_size: int
        """
        self._min_disk_size = min_disk_size

    @property
    def os_bit(self):
        r"""Gets the os_bit of this Image.

        **参数解释**: 操作系统位数。 **取值范围**: 32bit、64bit。 

        :return: The os_bit of this Image.
        :rtype: str
        """
        return self._os_bit

    @os_bit.setter
    def os_bit(self, os_bit):
        r"""Sets the os_bit of this Image.

        **参数解释**: 操作系统位数。 **取值范围**: 32bit、64bit。 

        :param os_bit: The os_bit of this Image.
        :type os_bit: str
        """
        self._os_bit = os_bit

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
        if not isinstance(other, Image):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
